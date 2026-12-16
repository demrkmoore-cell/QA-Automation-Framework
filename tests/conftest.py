import socket
import subprocess
import sys
import time

import httpx
import pytest

from app.main import app


@pytest.fixture
async def api_client():
    transport = httpx.ASGITransport(app=app)

    async with httpx.AsyncClient(
        transport=transport,
        base_url="http://test"
    ) as client:
        yield client


def _stop_server(process: subprocess.Popen) -> None:
    if process.poll() is not None:
        return

    process.terminate()

    try:
        process.wait(timeout=5)
    except subprocess.TimeoutExpired:
        process.kill()
        process.wait(timeout=5)


@pytest.fixture
def app_server():
    host = "127.0.0.1"

    for attempt in range(3):
        with socket.socket() as sock:
            sock.bind((host, 0))
            port = sock.getsockname()[1]

        process = subprocess.Popen(
            [
                sys.executable,
                "-m",
                "uvicorn",
                "app.main:app",
                "--host",
                host,
                "--port",
                str(port),
            ],
        )

        base_url = f"http://{host}:{port}"
        started = False

        for _ in range(50):
            if process.poll() is not None:
                break

            try:
                with httpx.Client(timeout=1.0) as client:
                    response = client.get(f"{base_url}/health")
                    if response.status_code == 200:
                        started = True
                        break
            except httpx.RequestError:
                time.sleep(0.1)

        if started:
            break

        _stop_server(process)

        if attempt == 2:
            raise RuntimeError(
                "Application server failed to start after 3 attempts."
            )

    yield base_url

    _stop_server(process)
