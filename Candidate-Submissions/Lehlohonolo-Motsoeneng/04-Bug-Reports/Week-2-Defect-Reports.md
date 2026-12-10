# Week 2 Defect Reports and Management

**Status:** No Week 2 defects reported; Week 2 tests have not been run.

No defect has been created for this package. Do not copy an expected negative-auth response, a blocked test, a source-code observation or an unverified concern into the defect log as a confirmed application defect.

## Defect report template

Create one report only after reproducing an actual failure:

| Field | Required information |
|---|---|
| Defect ID | Unique ID, for example `W2-BUG-001` |
| Related test case | Exact `TC-W2-###` |
| Summary | Concise observable problem |
| Environment | URL/environment, browser and version |
| Preconditions | Account/data state, excluding secrets |
| Reproduction steps | Numbered steps that reproduce the issue |
| Expected result | Test case acceptance criterion |
| Actual result | What was actually observed |
| Evidence | Screenshot/log path with secrets removed |
| Severity | Impact: Critical, High, Medium or Low |
| Priority | Urgency: P1, P2, P3 or P4; classify separately |
| Status/owner | Current lifecycle state and responsible owner |
| Retest | Retest date, result, evidence and same defect ID |

## Lifecycle

1. **New:** reproducible failure recorded with evidence.
2. **Triage:** confirm scope, reproduce, assess impact and set severity/priority separately.
3. **Open/In Progress:** accepted and assigned for investigation/fix.
4. **Fixed:** owner reports a fix; this is not yet a QA closure.
5. **Retest:** rerun the original steps and focused regression checks.
6. **Closed:** expected behavior is observed and evidence is attached.
7. **Reopened:** the same defect reproduces after the claimed fix.
8. **Deferred:** accepted for later work with rationale, owner and review date.

Do not close a defect based only on a code change. Keep the original defect ID through retest. Record rejected or duplicate reports with a reason without presenting them as confirmed defects.

## Severity and priority

- **Severity** measures impact: Critical (core use/data integrity blocked), High (major workflow unusable), Medium (noticeable functional issue with a workaround), Low (minor or cosmetic issue).
- **Priority** measures urgency: P1 (immediate), P2 (current release cycle), P3 (scheduled when capacity allows), P4 (optional/low urgency).

Severity and priority are separate fields; a high-impact issue may have a different priority based on release context. Never infer one automatically from the other.
