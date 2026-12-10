# Test Data

Use synthetic values only. These values are examples, not real identities or credentials. Substitute valid application-specific data and avoid publishing passwords or tokens.

| Data ID | Example | Purpose |
|---|---|---|
| TD-01 | Name `QA Sample`; email `qa+run001@example.com`; unique synthetic password held locally | Valid registration |
| TD-02 | Email `not-an-email` | Invalid email format |
| TD-03 | Blank name, email or password | Required-field validation |
| TD-04 | Previously registered synthetic email | Duplicate-account handling |
| TD-05 | Known visible product name (for example `Blue Top`) | Exact/partial search if available |
| TD-06 | `no-such-product-qa-001` | Search empty state |
| TD-07 | One available product; quantity 1 | Cart baseline |
| TD-08 | Quantity 0, negative, non-numeric, and agreed max boundary | Cart validation |
| TD-09 | Fictional address `1 Test Street`, city `Cape Town`, postcode `8000` | Checkout form |
| TD-10 | Malformed email `qa@@example..com`; phone `abc` | Checkout validation |
| TD-11 | Long text at agreed maximum and one character beyond | Boundary testing |

Keep test data separate from credentials. Define exact password rules, quantity bounds, field lengths and expected error copy with the product owner before asserting them. Public practice sites may reject synthetic reserved domains; follow their documented requirements without using personal data. Reset or clean up test accounts only through an authorized mechanism.

