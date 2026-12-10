# Week 2 QA Findings Report

**Candidate:** Lehlohonolo Motsoeneng  
**Project:** PathFinder AI  
**Report date:** 2026-12-10  
**Phase:** Partial execution; documentation and evidence reconciled

## Scope and status

The Week 2 package covers functional execution, defect reporting and lifecycle, severity/priority classification, regression, introductory unit/integration testing and QA reporting.

| Result | Count |
|---|---:|
| Pass | 10 |
| Fail | 0 |
| Blocked | 0 |
| Not Run | 8 |
| **Total cases** | **18** |

Ten Week 2 cases have been executed: TC-W2-001, TC-W2-002, TC-W2-003, TC-W2-007, TC-W2-008, TC-W2-010, TC-W2-012, TC-W2-013, TC-W2-017 and TC-W2-018. The other eight remain Not Run. TC-W2-001 was performed by the candidate directly in the browser; TC-W2-018 is a records/evidence audit. The new authenticated application checks were read-only; no additional chat, pathway or account data was created. No Week 2 unit or integration test has been executed. Nine of 13 regression records are Pass; four remain Not Run. No Week 2 defect is confirmed or reported.

## Prerequisites and risks

- No Week 2 case CSV existed during the read-only audit; this package establishes the Week 2 baseline.
- An authorized QA account and an isolated QA backend are needed for remaining authenticated or data-writing scenarios. The live test session was authorized for read-only checks only; additional live data creation was not approved.
- Registration requires a controlled mailbox; Google OAuth requires a controlled provider account.
- The project manifest has no test script, and no existing unit/spec test files were found. An approved test runner and testable helper are prerequisites for the unit-testing exercise. Build/lint commands do not count as unit or integration tests.
- Failure injection must use an isolated QA service; do not disrupt the live application.
- Week 1 historical ledger remains 7 Pass / 13 Blocked; the latest full rerun was 17 Pass / 3 Blocked, and the later authentication retest was 2 Pass / 1 Fail. The combined current disposition is 19 Pass / 1 Fail; see the dated Week 1 reconciliation report.

## Evidence and defect summary

- Week 2 screenshots: 17 verified across the nine UI-executed cases. TC-W2-018 is supported by a separate validation report, not a browser screenshot. The other eight cases remain Not Run and have no execution evidence.
- TC-W2-003 evidence: `Screenshots/TC-W2-003/TC-W2-003-Protected-Route-Redirect-925x858-20261210.png`.
- TC-W2-012 evidence: `Screenshots/TC-W2-012/TC-W2-012-Invalid-Credentials-940x709-20261210.png`.
- TC-W2-013 evidence: `Screenshots/TC-W2-013/TC-W2-013-Invalid-Email-Validation-925x858-20261210.png`.
- TC-W2-017 evidence: three screenshots in `Screenshots/TC-W2-017/`, one per linked Week 1 validation scenario.
- TC-W2-001, TC-W2-002, TC-W2-007, TC-W2-008 and TC-W2-010 evidence is indexed in [Evidence-Index.md](Evidence-Index.md). The empty-chat Send button was partly covered by the Lovable editor badge, so the click was forced and this limitation is recorded; no message insert occurred.
- TC-W2-018 uses [Week-2-QA-Record-Completeness-Validation-20261210.md](Execution-Records/Week-2-QA-Record-Completeness-Validation-20261210.md) as its document-validation evidence.
- Week 2 defects: none confirmed.
- Defect-report fields and lifecycle are documented in [Week-2-Defect-Reports.md](../04-Bug-Reports/Week-2-Defect-Reports.md).
- Regression cases are listed in [Week-2-Regression-Test-Records.csv](Week-2-Regression-Test-Records.csv); 9 Pass and 4 remain Not Run.

## Completion conclusion

The Week 2 package is partially executed and remains incomplete. Eight cases and four linked regression records remain Not Run. An isolated QA backend, an approved unit-test runner and approval for any further live data writes are still required. The package is not evidence of overall application quality.
