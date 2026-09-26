import os


APP_BASE_URL = os.getenv(
    "APP_BASE_URL",
    "http://127.0.0.1:8000",
)

API_TIMEOUT = float(
    os.getenv(
        "API_TIMEOUT",
        "10",
    )
)
