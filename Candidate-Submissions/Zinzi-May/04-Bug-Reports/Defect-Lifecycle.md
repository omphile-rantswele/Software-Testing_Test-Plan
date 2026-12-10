# Defect Lifecycle

1. **New:** QA records a reproducible observation with environment and evidence.
2. **Triage:** team confirms validity, duplicate status, scope and severity/priority.
3. **Assigned / In Progress:** owner investigates and implements a fix.
4. **Fixed:** fix is available in a named build; this is not yet a verified closure.
5. **Ready for Retest:** QA receives build/version and repeatable setup.
6. **Closed:** retest meets expected behavior; related regression checks pass as agreed.
7. **Reopened:** original issue persists or recurs; add new evidence and build details.
8. **Deferred / Rejected / Duplicate:** record decision, rationale, owner and linked item; retain traceability.

Use the team’s actual workflow labels if different. Preserve history and never mark a defect fixed solely from a developer comment. A retest failure should be linked to the original report unless evidence shows a distinct problem.

