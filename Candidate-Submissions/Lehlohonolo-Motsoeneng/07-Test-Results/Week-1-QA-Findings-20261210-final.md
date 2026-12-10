# Week 1 QA Findings — Final Reconciliation

**Candidate:** Lehlohonolo Motsoeneng  
**Project:** PathFinder AI  
**Report date:** 2026-12-10  
**Environment:** https://aim-high-pathways.lovable.app/  
**Browser:** Chromium 150.0.7871.250; VS Code Code 1.149.0

## Execution results

| Record | Pass | Fail | Blocked | Not Run |
|---|---:|---:|---:|---:|
| Historical execution ledger | 7 | 0 | 13 | 0 |
| Latest full rerun | 17 | 0 | 3 | 0 |
| Authentication follow-up | 2 | 1 | 0 | 0 |
| Current combined per-case disposition | 19 | 1 | 0 | 0 |

The initial ledger and the 14:40 full rerun remain separate, preserved records. The combined disposition uses the later authentication follow-up for TC-W1-003, TC-W1-016 and TC-W1-019.

## Confirmed defect

- **W1-BUG-001 — Sign-out lands on `/auth` instead of `/`**
- **Related case:** TC-W1-019
- **Severity / priority:** Low / P3
- **Status:** Open
- **Observed:** The page displayed `/auth`; direct navigation to `/dashboard` redirected to `/auth`. A response listener observed HTTP 204, while browser events also reported `ERR_ABORTED` for the logout POST.
- **Remaining:** Investigate the route mismatch and obtain a clean observation of server-side session invalidation after the logout request completes.

## Limitations and unverified behavior

- **TC-W1-003:** The candidate reported that registration displayed a pending-confirmation response. The transient notice expired before evidence capture; the screenshot shows the cleared form. Confirmation completion and mailbox contents were not checked. Pass is based on the candidate's direct observation, with this evidence limitation disclosed.
- **TC-W1-016:** Pass applies only to the Google provider redirect entry point. No Google credentials were submitted; callback and authenticated session remain unverified.
- No other Week 1 defect is confirmed. The expected HTTP 400 for synthetic invalid credentials is not a defect.

## Evidence and preservation

The full evidence set contains 68 indexed PNGs, all verified readable. The authentication retest remains in its separate dated execution record. The original Week 1 ledger was not edited in this continuation. A pre-execution backup contains the prior all-Not-Run template and is not a byte-identical copy of the executed ledger.

No application source, dependencies, Supabase settings or database records were changed in this continuation. The previously approved account, conversation and pathway remain; no additional live application data was created.

## Conclusion

The 20 Week 1 cases have current per-case dispositions, but a full quality sign-off is not recommended while TC-W1-019 remains failed and open. TC-W1-003 evidence and TC-W1-016 OAuth completion limitations should remain visible in any submission.

