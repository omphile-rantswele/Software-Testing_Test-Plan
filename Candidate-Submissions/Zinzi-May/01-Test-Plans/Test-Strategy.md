# Test Strategy

**Status:** Proposed strategy; tailor to the assessment rubric and product requirements.

## Quality goals

Establish whether the main customer journey is understandable, functionally consistent and resilient to invalid input. Prioritize data integrity and user-visible outcomes: correct catalog/product information, predictable cart totals, safe validation, and clear recovery from errors. Demonstrate traceability and honest reporting.

## Risk-based priorities

- **P1 / Critical journey:** registration/login access, cart correctness, checkout validation and preventing misleading order confirmation.
- **P2 / Important:** catalog/search accuracy, product details, quantity/removal and navigation.
- **P3 / Quality polish:** responsive layout, copy, accessibility smoke checks and less-used error states.

Priority is a planning aid, not defect severity. Reassess after requirement review.

## Test methods

1. Static review of requirements, user flows and validation rules.
2. Manual functional tests and exploratory charters.
3. API contract tests using Postman (JSONPlaceholder demonstration endpoints).
4. Focused Selenium/pytest UI smoke tests using synthetic accounts.
5. Browser and viewport checks on agreed combinations.
6. Retest and targeted regression after fixes.

Use equivalence classes for valid/invalid inputs and boundary values for quantity, lengths and required fields. Use decision tables for combinations such as authentication/checkout states only when rules are known. Maintain requirement-to-case traceability.

## Execution and defect handling

Execute P1 cases first. Capture concise steps, expected/observed results, environment and sanitized screenshots/logs. Assign a unique ID; classify impact (severity) separately from urgency (priority). Reproduce before logging, avoid duplicate reports, and retest against the fixed build. Never turn assumptions into product defects.

## Automation policy

Automate stable, repeatable, high-value checks; keep business assertions explicit and independent of implementation details. Use explicit waits and accessible/stable selectors. Keep credentials/configuration out of source control. Review failures to distinguish product defects from environment, data and script issues. Manual exploration remains necessary for usability and unexpected behaviour.

## Non-functional checks

Perform lightweight, non-invasive checks for keyboard navigation, labels/focus, responsive layout, browser rendering and perceived/observed responsiveness. Record method and context. Do not claim formal accessibility, load, penetration or compliance certification.

## Measures

Report counts of planned, executed, passed, failed, blocked and not-run cases; pass rate over executed cases only; requirement coverage; open defects by severity/priority; and residual risks. Define the denominator and date/build. Blank templates contain no results.

