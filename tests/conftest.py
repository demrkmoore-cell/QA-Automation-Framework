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


@pytest.fixture
def app_server():
    host = "127.0.0.1"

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

    for _ in range(50):
        try:
            with httpx.Client() as client:
                response = client.get(f"{base_url}/health")
                if response.status_code == 200:
                    break
        except httpx.RequestError:
            time.sleep(0.1)
    else:
        process.terminate()
        process.wait()
        raise RuntimeError("Application server failed to start.")

    yield base_url

    process.terminate()
    process.wait()
