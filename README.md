# Cross-Platform QA Automation Framework

A cross-platform QA automation framework demonstrating API testing, UI automation, API-to-UI integration testing, reusable fixtures, Page Object Model design, configuration management, and CI validation across Windows, macOS, and Linux.

## Tech Stack

- Python 3.11
- Pytest
- Playwright
- Chromium
- FastAPI
- HTTPX
- Uvicorn
- GitHub Actions

## Test Coverage

### API Testing

- Health-check validation
- Product collection validation
- Product lookup by ID
- Negative testing for nonexistent products
- Product search validation
- HTTP status-code and response-body assertions

### UI Testing

- Product inventory display
- Product count validation
- Product-name validation
- Client-side product search/filtering
- Page Object Model implementation

### API-to-UI Integration

The integration test retrieves product data through the API and compares the API response with the product data displayed through the UI.

This validates consistency between backend API data and the user-facing application.

## Cross-Platform Design

The framework is designed to run on Windows, macOS, and Linux.

Cross-platform considerations include:

- Python-based test execution
- Relative project paths
- Dynamic application-server port allocation
- sys.executable for launching the application server
- Environment-based configuration
- No hard-coded operating-system-specific paths
- GitHub Actions matrix testing across three operating systems

## Configuration

Default configuration is provided through environment variables:

APP_BASE_URL=http://127.0.0.1:8000
API_TIMEOUT=10

A sample configuration is available in .env.example.

## Local Setup

### Linux/macOS

    python3 -m venv .venv
    source .venv/bin/activate

### Windows PowerShell

    python -m venv .venv
    .venv\Scripts\Activate.ps1

Install dependencies:

    python -m pip install -r requirements.txt

Install Chromium:

    python -m playwright install chromium

Run the complete test suite:

    python -m pytest

## CI/CD

GitHub Actions runs the complete test suite on Ubuntu, Windows, and macOS. The workflow is triggered automatically on pushes and pull requests, and it can also be started manually with GitHub Actions **Run workflow** (`workflow_dispatch`).

Each matrix job installs project dependencies, installs Chromium, and executes the full Pytest suite on its operating system.

The [GitHub Actions workflow history](https://github.com/demrkmoore-cell/QA-Automation-Framework/actions) shows the current Ubuntu, Windows, and macOS matrix runs. Open the latest successful run to inspect its commit, job results, and logs.

## Current Test Results

Local full regression: 8 passed

Coverage includes:

- 5 API tests
- 2 UI tests
- 1 API-to-UI integration test

## Author

DeMarko Moore

GitHub: @demrkmoore-cell
