# Sprint 9 — Urban Routes Automation Evaluation

## Original Evaluation Result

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

## Original Observations and Improvements

The initial evaluation identified the following areas for improvement:

- The `credit_card_option` locator used an absolute XPath. It was updated to a relative XPath for better maintainability.
- The `helpers.py` file required the initial `# no modificar` comment and proper final newline formatting. These adjustments were applied.

## Final Verification

After implementing the recommended changes, the automated test suite was executed again.

- **Test scenarios executed:** 8
- **Passed:** 8
- **Failed:** 0

All eight automated test scenarios passed successfully after the updates.

## Conclusion

The project received an approved evaluation with observations. The recommended improvements were implemented, and the updated version successfully passed all eight automated test scenarios.

The project demonstrates the use of POM architecture, reusable functions, explicit waits, and independent automated test scenarios.

**Author:** Jair Rafael Lemus Hernández  
**Project:** Urban Routes Automation
