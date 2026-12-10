# Manual Testing Execution Guide

## Before a run

- Confirm scope, approved URL, build/version, account type and whether the site is available.
- Review case preconditions and expected results; resolve assumptions where possible.
- Use synthetic data and prepare a run ID. Record browser/OS and timestamp.
- Ensure evidence storage is approved and sanitized.

## Execute a case

1. Open the case and set status to **Not Run** until execution begins.
2. Establish the stated preconditions; record deviations.
3. Follow steps in order without silently correcting the product.
4. Compare the observed behaviour with the expected result.
5. Enter concise actual result and status: Pass, Fail, Blocked, Not Run or Not Applicable.
6. For failure, capture safe evidence and create a defect report with exact reproducible steps.
7. For blocked/not applicable, state the reason and decision owner.

## Defect and retest

Check reproducibility and duplicates. Link defect ID to case and run. After a fix, record the new build and retest outcome separately; perform targeted regression on related functions. Keep the original result history.

## Practical checklist

- [ ] Registration, authentication, logout/session
- [ ] Listing/category/search/empty results
- [ ] Product detail and availability
- [ ] Cart add/change/remove/totals/empty state
- [ ] Checkout validation and safe stopping point
- [ ] Keyboard and responsive smoke checks
- [ ] Invalid inputs and recoverable errors
- [ ] Actual results, evidence, environment and status captured

