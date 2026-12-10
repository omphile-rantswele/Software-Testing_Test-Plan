# Sample Bug Reports — Hypothetical Only

> **All examples below are invented for learning. They are not defects discovered in Automation Exercise, JSONPlaceholder or any real system. Do not copy them into a live defect tracker as observed issues.**

## HYPOTHETICAL-001 — Cart total does not update after quantity change

- **Area:** Cart | **Severity:** High | **Priority:** P1 | **Status:** Hypothetical example
- **Preconditions:** Example product priced at 100.00 is in cart at quantity 1.
- **Steps:** 1. Open cart. 2. Change quantity to 2. 3. Recalculate/refresh cart.
- **Expected:** Quantity is 2 and line total is 200.00 (currency/tax rules per requirement).
- **Hypothetical actual:** Quantity displays 2 while line total remains 100.00.
- **Impact:** Customer may see an incorrect payable amount.
- **Evidence:** None; fabricated scenario.

## HYPOTHETICAL-002 — Registration accepts malformed email

- **Area:** Registration | **Severity:** Medium | **Priority:** P2 | **Status:** Hypothetical example
- **Preconditions:** Registration form is available.
- **Steps:** 1. Enter otherwise valid synthetic details. 2. Enter `not-an-email`. 3. Submit.
- **Expected:** Email validation blocks submission and explains the issue.
- **Hypothetical actual:** Account creation appears to proceed without a valid email.
- **Impact:** Account recovery/communications may fail.
- **Evidence:** None; fabricated scenario.

## HYPOTHETICAL-003 — Empty search has no recovery message

- **Area:** Product Search | **Severity:** Low | **Priority:** P3 | **Status:** Hypothetical example
- **Preconditions:** Search feature is available.
- **Steps:** 1. Search for a unique non-existent term. 2. Inspect results.
- **Expected:** A clear no-results message and a way to revise the query.
- **Hypothetical actual:** Results area remains blank with no explanatory text.
- **Impact:** User may mistake the page for a loading error.
- **Evidence:** None; fabricated scenario.

