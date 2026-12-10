# Final QA Report

**Run ID:** WC-HF-2026-12-10-01  
**Execution date:** 2026-12-10  
**Tester:** QA portfolio execution  
**Selected target:** [Deployed WC Hospital Feedback application](https://wc-hospital-feedback.vercel.app/)  
**Report status:** Actual results recorded; limitations and blocked cases retained explicitly.

## 1. Project overview

This run followed the user's selection of the deployed WC Hospital Feedback application. The repository also contains a separate e-commerce portfolio and e-commerce test cases. The selected application accepts patient feedback and is not an e-commerce application; product, cart and checkout coverage was therefore not applicable. The original ECOM case set remains planned and not run.

## 2. Testing objectives

- Confirm the deployed application and main public routes load.
- Verify client-side registration/login validation without sending credentials.
- Exercise the feedback form's validation and safe positive demo flow.
- Check protected-route behavior, error recovery and a mobile-sized viewport.
- Execute the prepared REST API checks and UI automation.
- Record observed defects and evidence without fabricating outcomes.

## 3. Application environment

| Component | Actual environment |
|---|---|
| Deployed UI | `https://wc-hospital-feedback.vercel.app/` |
| Deployment version | Public Vercel deployment; build identifier not visible |
| OS / browser | Windows 11 Pro / Microsoft Edge 158.0.4370.61 |
| UI automation | Playwright Test 1.65.2, Edge channel, headless |
| API | `https://jsonplaceholder.typicode.com` |
| API client | PowerShell `System.Net.Http.HttpClient` |
| Local source project | Next.js 14 / React / TypeScript; `package-lock.json` exists, but `node_modules` and `.env.local` were absent at inspection. `.env.example` contains placeholders. The selected deployed target was tested directly; the local source app was not started. |

## 4. Testing scope

**Executed:** home/navigation; registration field validation; login field validation; feedback form validation/submission in the application's browser-local DEMO MODE; protected route redirect; deliberate not-found route/recovery; emulated mobile viewport; 8 JSONPlaceholder API checks.

**Not applicable to selected target:** e-commerce product listing/search/details, cart add/update/remove, checkout and payment.

**Blocked:** live account creation, duplicate-account check, successful login, unregistered/wrong-password authentication and logout, because these would require creating external identity data or transmitting credentials. No real patient feedback was submitted.

## 5. Testing methodology

Risk-focused functional checks used positive, negative and boundary inputs, black-box UI automation, REST status/body/header checks, a safe mobile viewport smoke check and an explicit error-route test. Synthetic values only. The positive feedback submission was performed in the UI's labelled DEMO MODE, which states changes are stored only in the browser. No load, penetration, accessibility certification or production data testing was performed.

## 6. Manual testing results

| Result | Count |
|---|---:|
| Pass | 10 |
| Fail | 1 |
| Blocked | 6 |
| Total | 17 |

See [executed hospital-app cases](../03-Test-Cases/WC-Hospital-Feedback-Executed-Cases.md) for case-by-case actuals. The login blank-field mismatch is `DEF-002`. A sample synthetic feedback item was created and verified in DEMO MODE / My Submissions; it was not sent to the production feedback API.

## 7. API testing results

Eight requests were actually executed and validated:

| Case | Method / endpoint | Actual status | Time | Outcome |
|---|---|---:|---:|---|
| API-TC-001 | GET `/posts/1` | 200 | 212 ms | Pass; JSON fields/types and ID validated |
| API-TC-002 | GET `/posts/999999` | 404 | 41 ms | Pass; missing resource |
| API-TC-003 | GET `/posts?userId=1` | 200 | 35 ms | Pass; all records userId 1 |
| API-TC-004 | POST `/posts` | 201 | 784 ms | Pass; synthetic body echoed |
| API-TC-005 | POST `/posts` missing title | 201 | 315 ms | Pass as fixture observation; service is permissive |
| API-TC-006 | PUT `/posts/1` | 200 | 777 ms | Pass; submitted values echoed |
| API-TC-007 | DELETE `/posts/1` | 200 | 296 ms | Pass; simulated delete response |
| API-TC-008 | GET `/unknown` | 404 | 77 ms | Pass; unknown route |

Every response had `Content-Type: application/json; charset=utf-8`. The API assertions passed **8/8**. JSONPlaceholder simulates writes; no persistence is claimed. Postman was not used for execution. Detailed actual response bodies and headers are in [API-Execution-Results.json](../05-API-Testing/API-Execution-Results.json) and [API-Execution-Report.html](../05-API-Testing/API-Execution-Report.html).

## 8. Automation testing results

Playwright Test ran **14 tests: 13 passed, 1 failed, 0 skipped** (33.57 seconds). The failed assertion is the same login validation mismatch as `DEF-002`, not an automation setup error. Test output is in [junit.xml](../06-Automation-Testing/test-results/junit.xml), the machine-readable [Automation-Execution-Results.json](../06-Automation-Testing/Automation-Execution-Results.json), and [Automation-Execution-Report.html](../06-Automation-Testing/Automation-Execution-Report.html).

The original Selenium/Python examples target Automation Exercise, not the selected app. Python is unavailable in this environment, so those scripts were not run. A runnable Playwright suite was added for the selected deployed app.

## 9. Test execution summary

| Stream | Total | Pass | Fail | Blocked / skipped |
|---|---:|---:|---:|---:|
| Manual hospital app | 17 | 10 | 1 | 6 blocked |
| Playwright UI | 14 | 13 | 1 | 0 skipped |
| JSONPlaceholder API | 8 | 8 | 0 | 0 |
| E-commerce cases | 30 planned | 0 | 0 | 30 not run for selected target |

The manual and automated login failure refer to one unique product finding. Do not add them as two defects.

## 10. Defect summary

**One confirmed, open defect:** [DEF-002](../04-Bug-Reports/DEF-002-Login-Required-Field-Message.md), Low severity / P3. With both login fields empty, the UI says `Please enter a valid email address`; existing TC11 expects both required fields to be identified. No fix was supplied; not retested. No other genuine defect was confirmed in the tested scope. Existing examples labelled `HYPOTHETICAL-*` remain hypothetical.

## 11. Screenshot evidence

Screenshots are genuine captures from the deployed UI, automated test report and actual API execution record:

- [Application launch](Evidence/01-Application-Launch/Application-Launch.png)
- [Registration empty validation](Evidence/02-Registration-Testing/Registration-Empty-Validation.png)
- [Login empty validation / DEF-002](Evidence/03-Login-Testing/Login-Empty-Validation.png)
- [Protected route redirect](Evidence/03-Login-Testing/Protected-Feedback-Redirect.png)
- [Demo feedback validation and submission](Evidence/11-Feedback-Testing/)
- [API GET response](Evidence/07-API-Testing/API-GET-Response.png), [POST](Evidence/07-API-Testing/API-POST-Response.png), [PUT](Evidence/07-API-Testing/API-PUT-Response.png), [DELETE](Evidence/07-API-Testing/API-DELETE-Response.png)
- [Full API execution report screenshot](Evidence/07-API-Testing/API-Execution-Report.png), including negative 404 checks
- [Automation test results](Evidence/08-Automation-Testing/Automation-Test-Results.png)
- [DEF-002 screenshot copy](Evidence/09-Bug-Evidence/Bug-Evidence-DEF-002.png)
- [Final summary](Evidence/10-Test-Summary/Final-Test-Summary.png)

No e-commerce product/cart/checkout or login-success screenshot exists because those flows are not in the selected system or were blocked.

## 12. Test coverage

Coverage denominator for the selected application is the 17 existing hospital-feedback cases: 10 pass, 1 fail, 6 blocked. Additional automation checks expand validation paths but do not change that manual-case denominator. API coverage is 8/8 designed cases. The separate 30-case e-commerce suite remains unexecuted.

## 13. Outstanding issues

- Triage and fix DEF-002 if TC11 wording is confirmed.
- Provide an approved disposable auth tenant/account to cover registration/login success and credential-negative cases.
- Run logout/retest after authenticated access is available.
- Execute e-commerce cases against a separately selected e-commerce target.
- Run a post-fix regression; no fix was available in this run.
- Validate on physical mobile devices if required.

## 14. Recommendations

1. Confirm the application target and assessment rubric before combining the e-commerce portfolio with the hospital-feedback app.
2. Resolve and retest DEF-002 on a named build.
3. Keep all identity data synthetic and use an approved test tenant for auth tests.
4. Execute the e-commerce plan separately; do not mark unavailable product/cart flows as passed.
5. Continue using the local-only demo for safe feedback-flow practice and retain sanitized evidence.

## 15. Final conclusion

The deployed WC Hospital Feedback application loaded and the safe public/demo flows were exercised successfully, but the run is **not a release certification**. One low-priority validation-message defect was observed. Authentication coverage is incomplete, checkout is not applicable, and the e-commerce case set was not executed against this system. Decisions should account for those gaps and the open DEF-002.
