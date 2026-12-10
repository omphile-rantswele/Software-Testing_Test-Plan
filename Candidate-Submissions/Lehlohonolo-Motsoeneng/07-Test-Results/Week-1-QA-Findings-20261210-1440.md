# Week 1 QA Findings — Authenticated Rerun

**Candidate:** Lehlohonolo Motsoeneng  
**Project:** PathFinder AI  
**Run date:** 2026-12-10  
**Environment:** https://aim-high-pathways.lovable.app/  
**Browser:** Chromium 1.149.0  
**Execution record:** [Week-1-Execution-Results-Run-20261210-1440.csv](Execution-Records/Week-1-Execution-Results-Run-20261210-1440.csv)

## Summary

All 20 Week 1 cases received a disposition in this rerun. The earlier execution ledger was preserved; this file records the new run separately.

| Result | Count |
|---|---:|
| Pass | 17 |
| Fail | 0 |
| Blocked | 3 |
| Not Run | 0 |
| **Total** | **20** |

The user signed in directly in the shared browser. Credentials were not provided to the assistant or written to files. The authenticated dashboard and sign-in outcome were observed in the browser.

## Blocked cases

- **TC-W1-003:** No dedicated candidate-controlled mailbox was confirmed for safely creating a new production account.
- **TC-W1-016:** Google OAuth was not invoked because no controlled QA Google account was confirmed.
- **TC-W1-019:** The client navigated to `/auth` and a subsequent protected-route request redirected to `/auth`, but the browser reported the Supabase logout POST as `ERR_ABORTED` during the immediate route probe. Server-side logout completion is inconclusive; repeat with the logout response allowed to finish before probing. This is not recorded as a confirmed defect.

## Observations

- The live landing page returned HTTP 200. Its expected title and primary navigation were present; no console errors or failed requests occurred during that page check.
- The signed-in dashboard loaded all five pathway categories. A Study conversation was created; the documented chat prompt and Work quick choice each received assistant responses. Empty Send and Enter attempts created no message.
- A pathway was generated, saved and displayed in My plans. The Saved control was disabled, and only one saved card was present. No duplicate save was attempted.
- After refreshing the existing chat, user/assistant messages were restored in chronological order. The generated pathway card itself did not reappear in the chat view; the saved plan remained available in My plans. This observation did not violate the current TC-W1-018 acceptance criteria.
- TC-W1-008 produced the expected HTTP 400 and “Invalid login credentials” response for a synthetic nonexistent account. Its related console resource error is expected for that negative test, not a defect.
- One authorized test conversation and one pathway remain in the account. They were not deleted.
- No confirmed defects were identified. The structured [defect register](../04-Bug-Reports/Week-1-Defect-Log.csv) remains empty.

## Evidence and record integrity

- **New screenshots:** 20, one per Week 1 case in this rerun.
- **Evidence location:** `07-Test-Results/Screenshots/TC-W1-001/` through `TC-W1-020/`
- Every new run record references a screenshot listed in [Evidence-Index.md](Evidence-Index.md). All 20 PNGs were verified for existence, valid chunk checksums and successful image-data decompression.
- The rerun CSV contains 20 unique matching test IDs. The original [Week-1-Execution-Results.csv](Week-1-Execution-Results.csv) was not overwritten.
- No Week 2 test-cases CSV was found in the candidate folder, so Week 2 cases were not assessed or executed.
- No supplied login credentials, tokens or cookies were recorded in project files. Synthetic negative-test values were not persisted.

## Conclusion and remaining work

The core public and authenticated Week 1 flows were observed working for the cases marked Pass. Full completion is not claimed: registration, Google OAuth and confirmed server-side sign-out remain blocked or inconclusive. Confirm a controlled test mailbox and QA Google account, then retest TC-W1-003, TC-W1-016 and TC-W1-019. Locate or supply the Week 2 test-case CSV before Week 2 testing.
