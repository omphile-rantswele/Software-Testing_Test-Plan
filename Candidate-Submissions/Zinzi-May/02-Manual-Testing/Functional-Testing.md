# Functional Testing

Functional testing checks what the application does against agreed user and business requirements.

## Walkthrough

1. **Registration:** create a synthetic account with valid required fields. Verify account outcome and useful confirmation; repeat with missing/invalid email and duplicate email.
2. **Login:** use valid and invalid credentials. Verify access, clear error feedback, no leaked account secrets and logout/session behaviour.
3. **Catalog/search:** navigate categories; search a known product, partial term, mixed case and a term with no matches when supported. Verify results are relevant and empty state is informative.
4. **Product detail:** open a listing and compare the selected product identity, price, image, description and availability.
5. **Cart:** add an item, inspect line item and totals, edit quantity, remove it, and verify empty-cart behaviour.
6. **Checkout:** enter synthetic delivery data, inspect validation and summary. Never submit real payment information. Verify confirmation only when the practice flow is designed to provide one.
7. **Error handling:** use invalid form inputs or a safe invalid route; verify feedback, recovery and data retention.

## Examples

- Given one in-stock item, when it is added, then the cart shows the same item and an accurate quantity.
- Given a required email field is empty, when the form is submitted, then submission is prevented and a clear validation cue is shown.
- Given no search matches, when the query is submitted, then the user sees an empty result state and can change the query.

These are expected behaviours for the portfolio model and must be checked against the selected application before being treated as product requirements.

