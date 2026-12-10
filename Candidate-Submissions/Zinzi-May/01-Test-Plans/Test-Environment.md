# Test Environment

## Proposed setup

| Component | Proposal / record for each run |
|---|---|
| UI practice site | Automation Exercise, `https://automationexercise.com/` |
| API practice service | JSONPlaceholder, `https://jsonplaceholder.typicode.com` |
| Browser | Chrome or Firefox; record exact version |
| OS | Record edition/version and architecture |
| Automation | Python 3.10+ recommended, pytest, Selenium 4, matching browser |
| API client | Postman desktop/web; record version |
| Network | Record relevant proxy/VPN restrictions; do not bypass access controls |
| Build/date | Public-site version may be unknown; capture date/time and visible build if available |

## Configuration and setup

Use a clean browser profile where practical. Install dependencies in a virtual environment. Set `BASE_URL` and `BROWSER` only for authorized test environments. Default automation URL is the public demo. Selenium Manager may obtain a compatible driver; networks that block it require an approved local driver setup. See the automation README.

## Test data and privacy

Use unique synthetic emails in the form `qa+<run-id>@example.com` only where the service accepts them. Use fictional names and addresses. Do not use real people, real credentials or payment details. Avoid putting secrets in test code, console output, screenshots, spreadsheets or Git. Delete/reset demo data only through documented controls.

## Environment record

For each execution fill: run ID, tester, date/time/timezone, URL, browser/version, OS/version, app build/version, account type, network condition, test data reference, and known limitations. Blank fields mean not recorded.

