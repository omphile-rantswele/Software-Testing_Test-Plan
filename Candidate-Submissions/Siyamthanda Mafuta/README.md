# Software Testing & QA Portfolio: NetSentry 1.0 (Part 11 – Testing Strategy)

This repository holds the QA deliverables for **NetSentry**, a Network Monitoring and Security Management Platform. The material is derived from **Part 11 – Testing Strategy** of the *NetSentry System Analysis and Design Document*.

| Item | Detail |
|---|---|
| Source document | System Analysis and Design Document (ID: NS-SAD-001) |
| Source version | 0.1 – Draft for review (24 November 2026) |
| Release under test | NetSentry 1.0 (backend 1.0.0, web console 1.0.0, migrations 0001 to 0003) |
| Part covered | Part 11 – Testing Strategy (sections 11.1 to 11.11) |
| Programme | CAPACITI – Software Testing & Quality Assurance |

## About NetSentry

NetSentry monitors network devices (ICMP and SNMP), raises alerts, manages incidents, runs discovery and security detection, and produces reports. The design covers scope, requirements, architecture, data, API, security, testing and roadmap (Parts 00 to 12). This repository covers **testing only**.

## Repository structure

```
software-testing-qa-portfolio/
├── 01-test-plans/          Test plan                       (PDF – submitted)
├── 02-manual-testing/      Manual and acceptance testing   (PDF – submitted)
├── 03-test-cases/          Test case catalogue             (PDF – submitted)
├── 04-bug-reports/         Defect log                      (PDF – submitted)
├── 05-api-testing/         API testing evidence
├── 06-automation-testing/  Automated test scripts
├── 07-test-results/        Automated run results and coverage
└── 08-final-qa-project/    Final QA project
```

Only folders **01 to 04** are submitted as PDF documents.

## Submitted deliverables

| Folder | File | Contents | Part 11 source |
|---|---|---|---|
| `01-test-plans` | `NetSentry_1.0_Test_Plan.pdf` | Objectives, Release 1.0 test plan, test levels, conformance to plan, environments, CI pipeline, entry/exit criteria, risks, sign-off | 11.1 to 11.4, 11.6, 11.7, 11.11 |
| `02-manual-testing` | `NetSentry_1.0_Manual_Testing.pdf` | Manually executed cases, pending manual cases (TC-26 to TC-34), acceptance test execution, summary | 11.2, 11.7 to 11.9 |
| `03-test-cases` | `NetSentry_1.0_Test_Cases.pdf` | 34 test cases (TC-01 to TC-34), sample acceptance tests (AT-01 to AT-08) and their mapping | 11.5, 11.8, 11.9 |
| `04-bug-reports` | `NetSentry_1.0_Bug_Reports.pdf` | Severity scale, defect summary, Part A (fixed) and Part B (open) defects | 11.6, 11.7, 11.10 |

## Testing approach in brief

- **Test pyramid:** many fast unit tests, fewer integration and end-to-end tests.
- **Simulated devices:** network behaviour is tested against simulated SNMP and ICMP agents, so no real hardware is needed in CI.
- **Continuous security and performance testing**, not only before release.
- **Traceability:** every Must requirement has at least one test traced to its ID.
- **Test levels:** unit (backend and frontend), integration, simulation, contract, end-to-end, performance, security, lab/system and user acceptance.

**Tools named in the strategy:** Pytest, hypothesis, Vitest, Testing Library, httpx, testcontainers, snmpsim, Schemathesis, Playwright, Locust, Bandit, pip-audit, npm audit, OWASP ZAP, GNS3.

## Results at this baseline

**Test cases**

- 34 test cases defined: 25 automated (A) and 9 manual (M).
- 24 executed (TC-01 to TC-24), all passed.
- 9 pending (TC-26 to TC-34): lab, Windows, performance, browser, UAT and backup tests.

**Automated suites**

| Suite | Executed | Passed |
|---|---|---|
| Backend unit and integration (pytest) | 97 | 97 |
| Frontend UI tests (Vitest) | 19 | 19 |
| API-to-UI mapping checks | 52 | 52 |

Measured backend statement coverage is 87% (services 87%, which meets the 80% gate).

**Sample acceptance tests (AT-01 to AT-08)**

| Result | Tests |
|---|---|
| Pass | AT-01, AT-02, AT-03, AT-07 |
| Partial | AT-04, AT-05 |
| Fail | AT-06 |
| Not yet executed | AT-08 |

**Defects**

| Severity | Found | Closed | Open, deferred or change request |
|---|---|---|---|
| 1 | 0 | 0 | 0 |
| 2 | 13 | 10 | 3 |
| 3 | 21 | 7 | 14 |
| 4 | 9 | 1 | 8 |
| **Total** | **43** | **18** | **25** |

## Release readiness

Release 1.0 is **not yet ready** against the exit criteria. Three Severity 2 items are open and must be closed or formally re-classified:

- **DEF-019:** SNMPv3 not validated against a real device (run TC-26).
- **DEF-023:** credential encryption differs from the design (Fernet instead of AES-256-GCM).
- **DEF-025:** device deletion removes history instead of retaining it.

Manual cases TC-26 to TC-34 also still need to be executed.

## Known gaps against the planned strategy

- Real-browser end-to-end tests (Playwright) and load tests (Locust) are not done.
- Contract testing uses mapper checks instead of Schemathesis.
- Security scanners (Bandit, pip-audit, npm audit, ZAP) have not been run.
- The CI workflow is written but has not been run.
- Accessibility (WCAG) review and POPIA documentation are not produced.

## How to read these documents

- IDs follow one scheme throughout: `TC-xx` test cases, `AT-xx` acceptance tests, `DEF-xxx` defects, `FRxx` / `NFRxx` requirements (defined in Part 02 of the design document).
- Severity: 1 = data loss, security breach or platform down; 2 = core function broken without workaround; 3 = degraded function; 4 = cosmetic or minor.
- Defect status values: Open, Closed, Deferred, Change request.
- References such as "11.6" inside tables point to sections of Part 11 of the source document.

## Source

*NetSentry – Network Monitoring and Security Management Platform, System Analysis and Design Document*, NS-SAD-001, v0.1, Part 11 – Testing Strategy.
