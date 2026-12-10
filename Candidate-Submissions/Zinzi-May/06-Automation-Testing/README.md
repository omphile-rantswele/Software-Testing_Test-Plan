# Selenium UI Automation

## Prerequisites

- Python 3.10 or later.
- Chrome or Firefox installed.
- Network access to the authorized practice URL.

## Install

From this directory, create and activate a virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If PowerShell script activation is restricted, use `.\.venv\Scripts\python.exe` directly or activate with the shell appropriate to your machine. Do not weaken machine-wide policy to run the portfolio.

## Run

```powershell
python -m pytest -v
```

Run a focused test:

```powershell
python -m pytest -v test_login.py
```

The default browser is headless Chrome and the default base URL is `https://automationexercise.com`. Selenium Manager attempts to resolve the driver. To use Firefox or show the browser:

```powershell
$env:BROWSER = "firefox"
$env:HEADLESS = "false"
python -m pytest -v
```

Override the practice environment only when authorized:

```powershell
$env:BASE_URL = "https://automationexercise.com"
```

## Expected output example (illustrative, not an executed result)

```text
============================= test session starts =============================
collected 3 items
test_cart.py::test_add_product_to_cart PASSED
test_login.py::test_login_rejects_invalid_credentials PASSED
test_product_search.py::test_search_returns_matching_product PASSED
============================== 3 passed in 12.34s =============================
```

This is a format example only. No tests have been run as part of this portfolio creation; actual outcomes depend on current site, browser and network.

## Troubleshooting

- **Driver/session startup error:** update browser; check Selenium Manager network access; try the other supported browser.
- **Timeout or missing element:** inspect the current public page, confirm the URL, and determine whether markup/content changed before adjusting selectors.
- **Site unavailable/rate-limited:** retry later and record as blocked; do not report a product failure without evidence.
- **Headless-only issue:** set `HEADLESS=false` to observe the flow.
- **Import error:** activate the virtual environment and install `requirements.txt`.
- **Flaky behavior:** prefer explicit waits and deterministic synthetic data; investigate the cause rather than adding long sleeps.

Never use real credentials, payment data or personal data in these scripts.

