# Recommendations

## Before execution

- Confirm the current CAPACITI programme rubric, assessor expectations and required submission format with the mentor.
- Obtain/baseline acceptance criteria for duplicate registration, search matching, cart quantities, tax/fees, checkout and error handling.
- Record environment, application version/date, supported browsers and feature availability.

## During execution

- Prioritize authentication, cart calculation and checkout validation based on user and business risk.
- Use synthetic data, avoid real payment flows, and protect screenshots/logs from secrets and personal information.
- Link each case to requirement, run, evidence and defect ID; clearly separate actual behavior from assumptions.
- Record blocked and not-run cases with reasons; do not inflate coverage by counting designed cases as executed.

## After execution

- Retest fixes on the named build and perform targeted regression around affected journeys.
- Review defects with product/development stakeholders; agree residual risk and release decision with the accountable owner.
- Maintain the test suite as the UI and API evolve, and add tests for verified high-impact regressions.
- Seek a second-person review of test cases, evidence and final reporting before submission.

## Limitations

Public practice sites are mutable and do not provide a controlled release baseline. JSONPlaceholder writes do not persist. The automation sample is a smoke suite, not a complete assurance or compliance assessment. Replace assumptions with approved requirements and actual evidence.

## Run-specific follow-up — 2026-12-10

- Triage `DEF-002` against the approved login validation copy, then retest on a named deployment.
- Obtain an approved disposable auth tenant/account before attempting live sign-up or password-based cases.
- Execute the original e-commerce cases against an e-commerce target; the selected WC Hospital Feedback app cannot satisfy product/cart/checkout scenarios.
- Treat the 390×844 viewport check as a smoke check, not physical-device compatibility evidence.

