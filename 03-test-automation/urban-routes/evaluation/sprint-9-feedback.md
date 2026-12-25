# Sprint 9 — Urban Routes Automation Evaluation

## Evaluation Result

**Status:** Approved with observations  
**Automated tests:** 8  
**Passed tests:** 8/8  
**Execution time:** 37 seconds

## Technical Evaluation

The project successfully implemented an automated test suite for the Urban Routes taxi ordering workflow.

### Strengths

- Implemented the Page Object Model (POM) design pattern.
- Organized page locators and interactions in `pages.py`.
- Created eight independent test scenarios in `main.py`.
- Used explicit waits with WebDriverWait and expected_conditions.
- Implemented reusable helper functions.
- Used assertions to validate expected application behaviour.
- Included performance logging and test teardown.
- Organized test data in `data.py`.

### Observations

- The `credit_card_option` locator uses an absolute XPath. A more maintainable relative XPath was recommended.
- The `helpers.py` file should preserve the required initial comment and original final newline formatting.

## Conclusion

The project received an approved evaluation with observations. All eight automated tests passed successfully.

The feedback confirmed the correct implementation of the POM architecture, reusable functions, explicit waits, and independent test scenarios.

**Author:** Jair Rafael Lemus Hernández  
**Project:** Urban Routes Automation
