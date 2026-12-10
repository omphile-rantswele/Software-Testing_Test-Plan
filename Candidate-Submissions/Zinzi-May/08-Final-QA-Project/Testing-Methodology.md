# Testing Methodology

## Lifecycle

1. **Analyze:** review user journeys, requirements, constraints and risks; clarify ambiguities.
2. **Plan:** define scope, environments, tools, entry/exit criteria, schedule and responsibilities.
3. **Design:** create scenarios, detailed cases, traceability and synthetic data.
4. **Prepare:** verify access, browser/tool versions and safe test accounts.
5. **Execute:** run risk-first manual and API checks; use automation for repeatable smoke paths.
6. **Report defects:** document actual, reproducible deviations with evidence and impact.
7. **Retest/regress:** verify fixes and check adjacent features on the named build.
8. **Close/report:** reconcile case statuses, coverage, risks and recommendations; obtain review.

## Techniques

Equivalence partitioning, boundary-value analysis, positive/negative testing, risk-based prioritization, exploratory testing and requirements traceability. Select the technique appropriate to each rule; do not assume undefined boundaries.

## Status and metrics

Statuses are Pass, Fail, Blocked, Not Run and Not Applicable. Calculate pass rate over executed cases only and state the denominator. Keep designed, executed and requirement coverage distinct.

## Actual run record

Run `WC-HF-2026-12-10-01` used the deployed WC Hospital Feedback app for UI testing and JSONPlaceholder for API checks. Manual: 17 cases (10 Pass, 1 Fail, 6 Blocked); Playwright: 14 (13 Pass, 1 Fail); API: 8/8 Pass. The same login validation mismatch is counted once as defect DEF-002. E-commerce cases remain unexecuted because the selected UI target is not an e-commerce application.

