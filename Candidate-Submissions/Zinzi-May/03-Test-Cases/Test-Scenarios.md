# Test Scenarios

Scenarios are high-level coverage goals. Detailed steps and expected results are in `Test-Cases.md`.

| Scenario | Coverage | Cases |
|---|---|---|
| Register a new customer | Valid, missing, malformed and duplicate data | ECOM-TC-001–004 |
| Authenticate and end session | Valid/invalid credentials, empty inputs, logout | ECOM-TC-005–008 |
| Browse catalog | Listing, category/filter and empty result | ECOM-TC-009–011 |
| Search catalog | Exact, partial/no-match behavior when supported | ECOM-TC-012–014 |
| Inspect a product | Correct details and unavailable state | ECOM-TC-015–016 |
| Manage cart | Add, quantity boundaries, remove and empty cart | ECOM-TC-017–021 |
| Complete checkout | Valid flow, required fields and invalid contact data | ECOM-TC-022–025 |
| Validate forms and errors | Boundary input, server/network recovery | ECOM-TC-026–030 |

If a feature does not exist in the chosen demo, document the scope decision and mark related cases accordingly; do not treat an unavailable capability as an observed failure.

