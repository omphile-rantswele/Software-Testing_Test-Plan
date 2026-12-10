# Manual Testing Documentation

## Purpose and workflow

Manual testing evaluates real user-visible behaviour with a human observing context, usability and unexpected outcomes. Review a requirement, identify preconditions and data, perform one action at a time, compare actual with expected, record evidence and environment, then report a reproducible defect or clarify the requirement. A test is not passed because it was attempted: it needs an observed result that meets the agreed expectation.

## Practical activities

| Activity | Practical example | Evidence to record |
|---|---|---|
| Registration | Submit valid synthetic details; then omit password and try a previously used email | Sanitized inputs, validation text and resulting page |
| Login/authentication | Valid account, wrong password, blank fields, logout and protected-page navigation | Account type, message, redirect/session state |
| Product browsing | Browse categories, page/scroll, compare visible product names and prices | URL, selected category, product count/content |
| Product search | Search exact, partial, case variation and no-match terms if search exists | Search term, results, empty state; otherwise note feature unavailable |
| Product details | Open a result and compare name, image, description, price and stock | Product identity and discrepancies |
| Cart | Add product, change quantity, remove it and revisit cart | Item, quantity, unit/total price and persistence |
| Checkout | Continue with empty and valid synthetic address; stop before real payment | Field messages, order summary and safe completion state |
| Form validation | Required, malformed email, whitespace, long input and boundary lengths | Input class, message, focus and submit outcome |
| Error handling | Simulate safe offline/navigation error or use invalid route; recover/retry | Repro steps, user message, recovery and no data loss |

## Manual techniques

Use equivalence partitions (valid/invalid email), boundary checks (minimum/maximum accepted quantity), positive and negative paths, exploratory charters, checklist reviews and risk prioritization. Avoid guessing undocumented limits: ask for them or mark the expected result as an assumption awaiting confirmation.

## Recording and ethics

Use case IDs from `03-Test-Cases/Test-Cases.md`. Keep actual result, status, timestamp, environment and evidence path distinct. Redact personal data and tokens. Test only the approved public demo or authorized environment, and avoid real purchases.

