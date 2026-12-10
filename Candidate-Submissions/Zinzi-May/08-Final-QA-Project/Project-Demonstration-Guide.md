# Project Demonstration Guide

**Suggested duration:** 8–12 minutes; adjust to assessor guidance. This guide presents the actual WC Hospital Feedback run, not an e-commerce execution.

1. **Introduction (1 min):** explain that the selected deployed system is a hospital feedback app, distinct from the planned e-commerce portfolio.
2. **Plan (1 min):** show actual run scope, blocked authentication and demo-mode data isolation.
3. **Manual execution (2 min):** show registration/feedback validation screenshots and the TC11 expected-vs-actual login message.
4. **API (2 min):** show recorded JSONPlaceholder GET/POST responses and explain that writes are simulated; Postman was not used for the captured run.
5. **Automation (2 min):** run `npm test` from the automation folder and explain the 13/14 outcome and `DEF-002` failure.
6. **Defect/results (1–2 min):** show DEF-002, severity/priority rationale, execution workbook and coverage gaps.
7. **Close (1 min):** distinguish e-commerce tests not run from actual hospital-app results; summarize follow-up.

## Demo readiness

- [ ] Confirm deployed site availability and current selectors.
- [ ] Keep run reports and genuine screenshots; prepared examples remain labelled hypothetical.
- [ ] Use only synthetic accounts; never display secrets or personal data.
- [ ] Explain blocked/not-run status honestly.
- [ ] Prepare to explain one test design decision and one improvement.

