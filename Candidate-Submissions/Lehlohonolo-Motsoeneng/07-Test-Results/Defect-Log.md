# Week 1 Defect Log

**Candidate:** Lehlohonolo Motsoeneng  
**Project:** PathFinder AI  
**Review date:** 2026-12-10

## Confirmed defects

### W1-BUG-001 — Sign-out lands on authentication page instead of public landing page

- **Related test:** TC-W1-019
- **Severity:** Low
- **Priority:** P3
- **Status:** Open
- **Steps:** Open `/dashboard` in an authorized session, select Sign out, wait for the logout response, then open `/dashboard` directly.
- **Expected:** Logout completes and returns to `/`; later dashboard access redirects to `/auth`.
- **Actual:** The response listener observed HTTP 204, but browser events also reported `ERR_ABORTED` for the logout POST. The app displayed `/auth` rather than `/`; direct dashboard access redirected to `/auth`. The route mismatch is confirmed; server-side invalidation needs a clean retest.
- **Evidence:** `Screenshots/TC-W1-019/TC-W1-019-Sign-Out-Result-925x858-20261210.png` and `Screenshots/TC-W1-019/TC-W1-019-Protected-Route-After-Sign-Out-925x858-20261210.png`

The structured defect register is [Week-1-Defect-Log.csv](../04-Bug-Reports/Week-1-Defect-Log.csv). No other defect is confirmed. Blocked tests are not treated as failures.

## Follow-up

The dated authentication retest recorded TC-W1-003 as Pass based on the candidate-observed pending-confirmation response and TC-W1-016 as Pass for the provider redirect only. The OAuth callback and email confirmation completion were not verified. The authorized rerun created one test conversation and one pathway; no additional live data was created in the read-only continuation.

## Authenticated rerun — 2026-12-10

The later TC-W1-019 authentication retest confirmed the route mismatch recorded above as W1-BUG-001. TC-W1-008's HTTP 400 was the expected rejection of a synthetic nonexistent account, not a defect.

**Outstanding investigation detail:** During TC-W1-019, a response listener observed HTTP 204 while browser events also reported `ERR_ABORTED` for the logout POST. The route mismatch itself is confirmed; server-side session invalidation remains inconclusive. Retest after the logout request completes before probing `/dashboard`.
