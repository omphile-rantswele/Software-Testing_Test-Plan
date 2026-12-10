# Test Scope

## In scope

| Area | Coverage examples |
|---|---|
| Account | Registration valid/invalid inputs, duplicate email, login, logout/session feedback |
| Catalog | Listing content, categories/sort/search where provided, empty results |
| Product | Name, description, price, image, stock/availability and add-to-cart |
| Cart | Add/remove, quantity, totals, empty state and persistence expectations |
| Checkout | Required fields, address, review, validation and confirmation only where supported |
| Forms/errors | Required, malformed, boundary, server/network error and recovery |
| API | JSONPlaceholder posts GET/POST/PUT/DELETE, status, headers and response fields |
| Quality | Keyboard/accessibility smoke, usability, responsive and browser compatibility |

## Out of scope

Real payment transactions, real customer data, production account creation, payment card storage, destructive testing, high-volume load, penetration testing, source coverage and third-party internals. Do not attempt these on public demo services.

## Assumptions and constraints

The e-commerce model is a learning scope, not a validated specification. Public practice applications can change, reset data, constrain features or be unavailable. Confirm which features actually exist before execution. If search, registration or checkout is absent/disabled, record it as a scope gap, blocked or not applicable per mentor decision; do not infer a failure. JSONPlaceholder write methods simulate writes and are not persistent.

## Requirement traceability

Use requirement identifiers agreed with the mentor. Until supplied, case IDs `ECOM-TC-###` map to the feature areas above, not to approved product requirements. Record requirement ID, case ID, execution run, defect ID and evidence location in the execution workbook.

