# E-commerce Test Cases

**Status:** Designed, not executed. Actual result is intentionally blank; all statuses are **Not Run**. Expected results describe the portfolio model and require confirmation against the selected product. Use `ECOM-TC-001` etc. as traceability IDs.

## Registration

### ECOM-TC-001 — Register with valid details
- **Module:** Registration
- **Test Scenario:** A new customer creates an account with valid required data.
- **Preconditions:** Registration is available; synthetic email is unused.
- **Test Steps:** 1. Open registration. 2. Enter valid name, email and password. 3. Submit.
- **Test Data:** TD-01.
- **Expected Result:** Account is created once and a clear success/next-step message is shown.
- **Actual Result:** 
- **Status:** Not Run
- **Priority:** High

### ECOM-TC-002 — Reject malformed registration email
- **Module:** Registration
- **Test Scenario:** Invalid email format is rejected.
- **Preconditions:** Registration form is available.
- **Test Steps:** 1. Open registration. 2. Complete other fields. 3. Enter malformed email. 4. Submit.
- **Test Data:** TD-02.
- **Expected Result:** Submission is prevented or rejected with a clear email validation message.
- **Actual Result:** 
- **Status:** Not Run
- **Priority:** High

### ECOM-TC-003 — Require registration fields
- **Module:** Registration
- **Test Scenario:** Required values cannot be omitted.
- **Preconditions:** Registration form is available.
- **Test Steps:** 1. Leave a required field blank. 2. Submit. 3. Repeat for each required field.
- **Test Data:** TD-03.
- **Expected Result:** Each missing required value is identified; no incomplete account is created.
- **Actual Result:** 
- **Status:** Not Run
- **Priority:** High

### ECOM-TC-004 — Handle duplicate registration email
- **Module:** Registration
- **Test Scenario:** An email already associated with an account cannot silently create a duplicate.
- **Preconditions:** A synthetic account with the test email exists.
- **Test Steps:** 1. Open registration. 2. Enter the existing email and otherwise valid values. 3. Submit.
- **Test Data:** TD-04.
- **Expected Result:** Duplicate is safely rejected with actionable feedback; existing account is unchanged.
- **Actual Result:** 
- **Status:** Not Run
- **Priority:** Medium

## Login and authentication

### ECOM-TC-005 — Login with valid credentials
- **Module:** Login
- **Test Scenario:** A registered customer authenticates.
- **Preconditions:** Synthetic account exists and is active.
- **Test Steps:** 1. Open login. 2. Enter valid credentials. 3. Submit.
- **Test Data:** Authorized synthetic account.
- **Expected Result:** User reaches the authenticated state and sees the expected landing page.
- **Actual Result:** 
- **Status:** Not Run
- **Priority:** Critical

### ECOM-TC-006 — Reject incorrect password
- **Module:** Login
- **Test Scenario:** Incorrect credentials do not authenticate.
- **Preconditions:** Test account exists.
- **Test Steps:** 1. Open login. 2. Enter known email and incorrect password. 3. Submit.
- **Test Data:** Synthetic email and deliberately incorrect password.
- **Expected Result:** Access is denied and a useful, non-sensitive message is shown.
- **Actual Result:** 
- **Status:** Not Run
- **Priority:** Critical

### ECOM-TC-007 — Validate empty login fields
- **Module:** Login
- **Test Scenario:** Empty required values are validated.
- **Preconditions:** Login form is available.
- **Test Steps:** 1. Leave both fields blank. 2. Submit. 3. Repeat with one field blank.
- **Test Data:** TD-03.
- **Expected Result:** Login is not submitted; required field feedback is visible.
- **Actual Result:** 
- **Status:** Not Run
- **Priority:** High

### ECOM-TC-008 — Logout ends authenticated session
- **Module:** Authentication
- **Test Scenario:** A user can log out and cannot return to protected content using stale session state.
- **Preconditions:** Logged in to a synthetic account.
- **Test Steps:** 1. Select logout. 2. Reopen a protected page or use browser back. 3. Refresh.
- **Test Data:** Synthetic account.
- **Expected Result:** Session ends; protected content requires authentication or is safely unavailable.
- **Actual Result:** 
- **Status:** Not Run
- **Priority:** High

## Product listing and search

### ECOM-TC-009 — Display product listing
- **Module:** Product Listing
- **Test Scenario:** Catalog displays available products with identifiable details.
- **Preconditions:** Catalog is reachable.
- **Test Steps:** 1. Open catalog. 2. Inspect several product cards. 3. Open a product.
- **Test Data:** Visible catalog.
- **Expected Result:** Product cards show consistent identity and price; navigation opens the selected product.
- **Actual Result:** 
- **Status:** Not Run
- **Priority:** High

### ECOM-TC-010 — Browse a product category
- **Module:** Product Listing
- **Test Scenario:** Selecting a category filters or navigates to relevant products.
- **Preconditions:** Category controls and products exist.
- **Test Steps:** 1. Select a category. 2. Inspect results. 3. Return to all products.
- **Test Data:** One populated category.
- **Expected Result:** Results correspond to the selected category and user can return to the full listing.
- **Actual Result:** 
- **Status:** Not Run
- **Priority:** Medium

### ECOM-TC-011 — Show empty category state
- **Module:** Product Listing
- **Test Scenario:** A category with no products provides useful feedback.
- **Preconditions:** An empty category/filter can be reached.
- **Test Steps:** 1. Select an empty category/filter. 2. Observe result state. 3. Clear filter.
- **Test Data:** Empty category/filter.
- **Expected Result:** Empty state is clear and user can recover to a populated listing.
- **Actual Result:** 
- **Status:** Not Run
- **Priority:** Low

### ECOM-TC-012 — Search exact product name
- **Module:** Product Search
- **Test Scenario:** Exact product query returns the matching item.
- **Preconditions:** Search feature exists; known product is listed.
- **Test Steps:** 1. Enter exact product name. 2. Submit search. 3. Compare results.
- **Test Data:** TD-05.
- **Expected Result:** Matching product is present and unrelated products are not represented as exact matches.
- **Actual Result:** 
- **Status:** Not Run
- **Priority:** High

### ECOM-TC-013 — Search partial and case-varied term
- **Module:** Product Search
- **Test Scenario:** Search behavior is consistent for partial/case-varied input.
- **Preconditions:** Search feature and matching product exist.
- **Test Steps:** 1. Search a partial name. 2. Repeat with different letter case. 3. Compare results.
- **Test Data:** Part of TD-05 name, upper/lower-case variants.
- **Expected Result:** Results follow the documented matching rules; no crash or misleading results.
- **Actual Result:** 
- **Status:** Not Run
- **Priority:** Medium

### ECOM-TC-014 — Search for a product with no matches
- **Module:** Product Search
- **Test Scenario:** No-match search displays a useful empty state.
- **Preconditions:** Search feature exists.
- **Test Steps:** 1. Search a unique nonexistent term. 2. Observe message and recovery controls.
- **Test Data:** TD-06.
- **Expected Result:** No products are shown as matches; user receives a clear message and can revise/clear search.
- **Actual Result:** 
- **Status:** Not Run
- **Priority:** Medium

## Product details

### ECOM-TC-015 — Verify product details match listing
- **Module:** Product Details
- **Test Scenario:** Product detail page corresponds to the selected card.
- **Preconditions:** At least one catalog item exists.
- **Test Steps:** 1. Record a card's name and price. 2. Open it. 3. Compare name, price, image and description.
- **Test Data:** One visible product.
- **Expected Result:** Detail page identifies the same item and presents consistent information.
- **Actual Result:** 
- **Status:** Not Run
- **Priority:** High

### ECOM-TC-016 — Handle unavailable product
- **Module:** Product Details
- **Test Scenario:** An unavailable item cannot be purchased without clear feedback.
- **Preconditions:** An out-of-stock item exists or availability can be safely simulated.
- **Test Steps:** 1. Open unavailable item. 2. Attempt the available purchase action. 3. Observe message/cart.
- **Test Data:** Unavailable product.
- **Expected Result:** Purchase is prevented or explicitly handled; cart does not imply unavailable stock was reserved.
- **Actual Result:** 
- **Status:** Not Run
- **Priority:** High

## Shopping cart

### ECOM-TC-017 — Add one product to cart
- **Module:** Cart
- **Test Scenario:** Adding a product creates the correct cart line.
- **Preconditions:** Product is available; cart is empty or baseline recorded.
- **Test Steps:** 1. Open product. 2. Add to cart. 3. Open cart.
- **Test Data:** TD-07.
- **Expected Result:** Correct product appears with quantity one and expected unit price.
- **Actual Result:** 
- **Status:** Not Run
- **Priority:** Critical

### ECOM-TC-018 — Update cart quantity at valid boundary
- **Module:** Cart
- **Test Scenario:** Quantity changes to an allowed positive boundary.
- **Preconditions:** One item is in cart; quantity rule confirmed.
- **Test Steps:** 1. Set quantity to minimum allowed value. 2. Update cart. 3. Verify quantity and total.
- **Test Data:** TD-07 and agreed minimum.
- **Expected Result:** Quantity and line total are recalculated correctly.
- **Actual Result:** 
- **Status:** Not Run
- **Priority:** High

### ECOM-TC-019 — Reject invalid cart quantity
- **Module:** Cart
- **Test Scenario:** Zero, negative or non-numeric quantity is handled safely.
- **Preconditions:** Quantity is editable; valid rule confirmed.
- **Test Steps:** 1. Enter invalid quantity. 2. Update cart. 3. Observe value, message and total.
- **Test Data:** TD-08.
- **Expected Result:** Invalid quantity is rejected or normalized according to documented rule; total is not misleading.
- **Actual Result:** 
- **Status:** Not Run
- **Priority:** High

### ECOM-TC-020 — Remove product from cart
- **Module:** Cart
- **Test Scenario:** Removing an item updates cart contents and totals.
- **Preconditions:** Cart contains one product.
- **Test Steps:** 1. Remove product. 2. Refresh cart. 3. Verify item and total.
- **Test Data:** TD-07.
- **Expected Result:** Item is removed and totals/badge reflect the new cart.
- **Actual Result:** 
- **Status:** Not Run
- **Priority:** High

### ECOM-TC-021 — Display empty cart state
- **Module:** Cart
- **Test Scenario:** Empty cart is clearly represented.
- **Preconditions:** Cart is empty.
- **Test Steps:** 1. Open cart. 2. Inspect message and continue-shopping action.
- **Test Data:** Empty cart.
- **Expected Result:** Empty state is clear; no stale item or nonzero total is shown.
- **Actual Result:** 
- **Status:** Not Run
- **Priority:** Medium

## Checkout and validation

### ECOM-TC-022 — Continue checkout with valid synthetic details
- **Module:** Checkout
- **Test Scenario:** Valid delivery details allow progression to order review.
- **Preconditions:** Cart has an available product; checkout is supported.
- **Test Steps:** 1. Start checkout. 2. Enter required synthetic details. 3. Continue to review.
- **Test Data:** TD-09.
- **Expected Result:** User reaches a review step with the correct cart and delivery summary.
- **Actual Result:** 
- **Status:** Not Run
- **Priority:** Critical

### ECOM-TC-023 — Require checkout fields
- **Module:** Checkout
- **Test Scenario:** Missing required delivery fields block progression.
- **Preconditions:** Checkout form is reachable.
- **Test Steps:** 1. Leave required fields blank. 2. Continue. 3. Repeat for required fields individually.
- **Test Data:** TD-03.
- **Expected Result:** Progress is prevented and missing fields are identified without losing valid entries.
- **Actual Result:** 
- **Status:** Not Run
- **Priority:** Critical

### ECOM-TC-024 — Validate checkout email and phone
- **Module:** Form Validation
- **Test Scenario:** Malformed contact values are not accepted as valid.
- **Preconditions:** Checkout contact fields are available.
- **Test Steps:** 1. Enter malformed email/phone. 2. Continue. 3. Observe errors and retained values.
- **Test Data:** TD-10.
- **Expected Result:** Invalid contact data receives clear validation and checkout does not proceed incorrectly.
- **Actual Result:** 
- **Status:** Not Run
- **Priority:** High

### ECOM-TC-025 — Verify checkout review totals
- **Module:** Checkout
- **Test Scenario:** Review summary is consistent with cart.
- **Preconditions:** Cart has known item/quantity and checkout review is available.
- **Test Steps:** 1. Record cart item, quantity and total. 2. Open review. 3. Compare line items, subtotal and displayed charges.
- **Test Data:** One item and agreed quantity.
- **Expected Result:** Review reflects cart; any fees/tax are clearly itemized and totals calculate consistently.
- **Actual Result:** 
- **Status:** Not Run
- **Priority:** Critical

## Form validation and error handling

### ECOM-TC-026 — Validate text length boundary
- **Module:** Form Validation
- **Test Scenario:** Inputs at and beyond documented length boundaries are handled.
- **Preconditions:** Field and maximum length are known.
- **Test Steps:** 1. Enter exactly the agreed maximum. 2. Submit. 3. Repeat with one extra character.
- **Test Data:** TD-11.
- **Expected Result:** Boundary behavior matches documented rule with clear feedback and no truncation ambiguity.
- **Actual Result:** 
- **Status:** Not Run
- **Priority:** Medium

### ECOM-TC-027 — Handle whitespace-only required value
- **Module:** Form Validation
- **Test Scenario:** Whitespace does not bypass required-field validation.
- **Preconditions:** A required text field exists.
- **Test Steps:** 1. Enter spaces only. 2. Submit form. 3. Inspect result.
- **Test Data:** Spaces only.
- **Expected Result:** Whitespace-only value is rejected or normalized according to specification.
- **Actual Result:** 
- **Status:** Not Run
- **Priority:** Medium

### ECOM-TC-028 — Recover from safe navigation error
- **Module:** Error Handling
- **Test Scenario:** Invalid route produces useful error and a recovery path.
- **Preconditions:** Public demo is reachable.
- **Test Steps:** 1. Navigate to a harmless nonexistent route. 2. Observe error page. 3. Return to home/catalog.
- **Test Data:** Nonexistent path on approved practice site.
- **Expected Result:** Error is understandable, reveals no sensitive diagnostics and provides a working recovery path.
- **Actual Result:** 
- **Status:** Not Run
- **Priority:** Low

### ECOM-TC-029 — Handle interrupted network request
- **Module:** Error Handling
- **Test Scenario:** Recoverable network failure does not create false success.
- **Preconditions:** Safe network throttling/offline simulation is permitted in browser tools.
- **Test Steps:** 1. Start a non-destructive page request. 2. Simulate offline state. 3. Observe feedback. 4. Restore network and retry.
- **Test Data:** No sensitive data; non-destructive page request.
- **Expected Result:** Failure is communicated; no success is claimed; retry restores access without duplicate action.
- **Actual Result:** 
- **Status:** Not Run
- **Priority:** Medium

### ECOM-TC-030 — Preserve safe form data after validation error
- **Module:** Form Validation
- **Test Scenario:** Correctable validation feedback does not unnecessarily erase valid fields.
- **Preconditions:** Multi-field form is available.
- **Test Steps:** 1. Complete valid fields and one invalid field. 2. Submit. 3. Correct invalid field.
- **Test Data:** TD-09 plus one invalid TD-10 field.
- **Expected Result:** Valid entries remain available where safe; invalid field is identified; corrected form can proceed.
- **Actual Result:** 
- **Status:** Not Run
- **Priority:** Medium

