# Urban Routes — Automated Taxi Request Testing

## Project Overview

This project focuses on automated testing of the taxi request flow in the Urban Routes application.

The main objective is to validate the functionality of the Comfort ride selection process and verify different user interactions throughout the booking workflow.

## Technologies and Tools

- **Python 3** — Programming language.
- **Selenium WebDriver** — Browser automation.
- **pytest** — Test organization and execution.
- **Page Object Model (POM)** — Design pattern for separating page elements and interactions from test logic.
- **Git and GitHub** — Version control and project management.

## Project Structure

| File | Description |
|---|---|
| `main.py` | Contains the automated test scenarios. |
| `pages.py` | Defines page locators and interaction methods. |
| `helpers.py` | Contains reusable helper functions, including SMS confirmation code retrieval. |
| `data.py` | Stores test data and environment configuration. |
| `requirements.txt` | Lists project dependencies. |

## Test Coverage

The test suite includes eight independent automated scenarios:

1. Route configuration.
2. Comfort ride selection.
3. Phone number entry and verification.
4. Credit card registration.
5. Driver message submission.
6. Blanket and tissues selection.
7. Ordering two ice creams.
8. Taxi request modal verification.

## Requirements

- Python 3.10 or later.
- Google Chrome.
- An active Urban Routes test environment.

## Installation

Install the project dependencies:

```bash
py -m pip install -r requirements.txt
```

## Environment Configuration

The project uses an environment variable to configure the active Urban Routes test server.

Set `URBAN_ROUTES_URL` to the complete active server URL, including the `?lng=es` parameter.

For Windows PowerShell:

```powershell
$env:URBAN_ROUTES_URL = "YOUR_ACTIVE_SERVER_URL?lng=es"
```

The environment variable must be configured before running the tests.

## Running the Tests

From the project root directory, execute:

```bash
py -m pytest main.py -v
```

## Testing Approach and Implementation

The project demonstrates:

- Automated functional testing.
- Page Object Model implementation.
- Reusable helper functions.
- Explicit waits using Selenium WebDriverWait.
- Element visibility and interaction validation.
- Browser performance log inspection for SMS confirmation code retrieval.
- Assertions to verify expected application behavior.

## Execution Results

- **Test scenarios executed:** 8
- **Passed:** 8
- **Failed:** 0

All eight automated test scenarios passed successfully after the latest code updates.

The project received positive evaluation feedback for its test implementation, Page Object Model structure, and use of explicit waits.

## Author

**Jair Rafael Lemus Hernandez**

Junior QA Engineer | Manual Testing | API Testing | Test Automation
