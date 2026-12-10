# Automation Testing Documentation

## Purpose and application

The sample suite uses Python, pytest and Selenium WebDriver against the public [Automation Exercise](https://automationexercise.com/) practice storefront. It demonstrates a negative login check, product search and add-to-cart smoke flow. These examples are not evidence that the site was run or that its current UI matches the selectors. Public demo markup and availability can change.

## Structure

- `conftest.py`: shared browser and base-URL fixtures.
- `test_login.py`: rejects invalid credentials.
- `test_product_search.py`: searches for a known catalog product.
- `test_cart.py`: adds a catalog item and verifies its cart row.
- `requirements.txt`: Python test dependencies.

## Design and assertions

Tests use explicit waits for asynchronously rendered elements, stable data/test attributes where available, and assertions on user-visible outcomes. They avoid real credentials and payment flows. A failure may indicate a product issue, changed selectors/content, network/demo availability, or browser setup; inspect the traceback and reproduce manually before filing a defect. Do not mask failures with broad exception handling or arbitrary sleeps.

## Configuration and maintenance

Set `BASE_URL` to an authorized compatible practice environment. Set `BROWSER=chrome` or `firefox`; `HEADLESS=false` displays the browser for troubleshooting. Browser drivers may be managed by Selenium Manager. Keep versions recorded, dependencies isolated in a virtual environment and selectors aligned with current accessible markup. Do not store secrets in environment files committed to Git.

## Limitations

The suite is a small smoke sample, not exhaustive regression, load, security or accessibility testing. It does not execute a real checkout/payment. Search and cart assertions are subject to public-site behavior changes. Review `README.md` for setup, execution and example output.

