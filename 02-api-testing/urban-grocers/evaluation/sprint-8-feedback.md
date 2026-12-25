# Sprint 8 — Urban Grocers API Testing Evaluation

## Project Status
**Approved**

## Project Overview

This project focused on automating API tests for the kit creation functionality in Urban Grocers.

The test suite covered nine scenarios involving valid and invalid values for the `name` parameter.

## Technical Achievements

- Implemented nine test scenarios.
- Retrieved authentication tokens dynamically.
- Configured HTTP Authorization headers using Bearer tokens.
- Organized configuration, test data, requests, and test functions into separate modules.
- Implemented positive and negative assertions.
- Applied boundary value analysis.
- Used `.copy()` to avoid modifying original dictionaries.
- Added diagnostic information to assertion messages.

## Test Coverage

| Scenario | Expected HTTP Status |
|---|---:|
| Name with 1 character | 201 |
| Name with 511 characters | 201 |
| Empty name | 400 |
| Name with 512 characters | 400 |
| Special characters | 201 |
| Name with spaces | 201 |
| Numbers as text | 201 |
| Missing name parameter | 400 |
| Numeric data type | 400 |

## Code Organization

- `configuration.py`: Server and endpoint configuration.
- `data.py`: Test data and request headers.
- `sender_stand_request.py`: HTTP request functions.
- `create_kit_name_kit_test.py`: Test scenarios, helper functions, and assertions.
- `README.md`: Project documentation.

## Evaluator Feedback

The project was approved. The evaluator highlighted the modular structure, authentication flow, correct use of assertions, boundary value coverage, and diagnostic messages.

The evaluator also recommended expanding the README with more detailed explanations of the functions, technical decisions, and test results.

## Professional Skills Demonstrated

API Testing · Python · pytest · Requests · HTTP · JSON · Authentication · Test Design · Boundary Value Analysis · Assertions

## Author

Jair Rafael Lemus Hernandez

Junior QA Engineer
