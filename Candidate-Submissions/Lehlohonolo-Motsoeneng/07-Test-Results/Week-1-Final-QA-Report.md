# Week 1 QA Execution Summary

**Candidate:** Lehlohonolo Motsoeneng  
**Project:** PathFinder AI  
**Execution date:** 2026-12-10  
**Live environment:** https://aim-high-pathways.lovable.app/  
**Browser:** Chromium 1.149.0

## Testing scope

The 20 documented Week 1 manual cases cover public landing and authentication UI, form validation, authentication and protected-route behavior, dashboard and chat flows, saved pathways, session refresh, sign-out, and repeat-save behavior. The live application was tested only through the browser. No application source, Supabase settings, migrations, or production records were changed.

## Execution statistics

| Status | Count |
|---|---:|
| Pass | 7 |
| Fail | 0 |
| Blocked | 13 |
| Not Run | 0 |
| **Total** | **20** |

Passes were limited to observed public UI, client-side form validation, expected invalid-credential rejection, and signed-out protected-route redirection. Blocked cases have actual-result explanations and evidence; they were not treated as failures.

## Confirmed defects

No defects were confirmed. The defect log is [Defect-Log.md](Defect-Log.md), with the structured register at [Week-1-Defect-Log.csv](../04-Bug-Reports/Week-1-Defect-Log.csv).

## Blocked tests and outstanding prerequisites

- **TC-W1-003:** Candidate-controlled mailbox needed to safely test registration and any email confirmation.
- **TC-W1-007, TC-W1-010–TC-W1-015, TC-W1-017–TC-W1-019:** A candidate-controlled authenticated test account/session is required; chat, dashboard, saved-pathway, refresh, history, and sign-out behavior therefore remain unverified.
- **TC-W1-016:** A controlled QA Google account is required before invoking OAuth; provider behavior remains unverified.
- **TC-W1-020:** An authenticated session and generated pathway are required to test the repeat-save UI.

No account was created, OAuth was not invoked, no chat message was sent, and no pathway was saved during this run.

## Evidence and record verification

- Execution evidence: `07-Test-Results/Screenshots/TC-W1-001/` through `TC-W1-020/`
- Stage Two readiness evidence: `07-Test-Results/Screenshots/Stage-2-Application-Readiness/`
- Evidence index: [Evidence-Index.md](Evidence-Index.md)
- Execution ledger: [Week-1-Execution-Results.csv](Week-1-Execution-Results.csv)
- Test cases: [Week-1-Test-Cases.csv](../03-Test-Cases/Week-1-Test-Cases.csv)
- Verification matrix: [Week-1-Test-Case-Verification-Matrix.csv](../03-Test-Cases/Week-1-Test-Case-Verification-Matrix.csv)

All three CSV files passed parser-based validation: valid headers and row widths, 20 records apiece, unique IDs, and matching IDs across files. Each execution record has an actual-result explanation and its referenced screenshot exists. The 21 unique execution PNGs were checked for PNG signature, chunk CRCs, image-data decompression, and IEND; all 20 test-case folders exist. The five Stage Two screenshots also exist and are non-empty.

## Overall conclusion

**Partially verified; not ready for full functional sign-off.** The seven observed cases passed, but 13 authenticated/configuration-dependent cases are blocked. No failures or confirmed defects were observed. Obtain a controlled QA mailbox/account and the required test data, then execute the blocked cases sequentially before representing the full Week 1 suite as complete.
