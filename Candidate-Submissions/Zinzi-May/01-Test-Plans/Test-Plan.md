# E-commerce Application — Test Plan

**Document status:** Draft portfolio template  
**Version:** 1.0 | **Owner:** [Candidate] | **Review date:** [Date]

## 1. Purpose and objectives

Define a controlled, traceable test effort for a practice e-commerce web application. Objectives are to assess critical customer journeys, identify and communicate reproducible defects, evaluate agreed quality characteristics, and provide evidence-based release recommendations. Confirm the application specification and assessment rubric with the mentor; the public practice site may change independently.

## 2. Product and assumptions

Modelled customer journey: browse catalog → search/filter → inspect product → manage cart → provide customer/shipping details → review order → submit or receive a clear next step. Registration, authentication and validation are included. Automation examples use Automation Exercise; API examples use JSONPlaceholder separately. No production commerce integration, real payment or actual order fulfilment is assumed.

## 3. Scope

**In scope:** registration and login; catalog/listing and search; product details; cart quantity/removal/totals; checkout input and validation; error/empty states; API CRUD response contracts; focused browser UI automation; usability, compatibility, accessibility and performance observations.

**Out of scope unless explicitly authorized:** real payment processing, live customer data, production load/security testing, third-party provider internals, source-code coverage, and guarantees of legal/regulatory compliance.

## 4. Approach

Review available requirements and identify ambiguities. Design scenarios and cases, link them to requirements, prepare synthetic test data, execute risk-first manual tests, record evidence, log reproducible defects, retest fixes, and run regression around changed areas. Automate only stable, high-value repeatable UI checks. Test API requests independently. Report coverage against the agreed requirement set; mark unavailable functionality as blocked or not applicable rather than inventing results.

## 5. Test levels and types

- **System / end-to-end:** customer journey across UI components.
- **Functional:** business rules, navigation, field validation, cart and checkout.
- **API:** HTTP method, status, headers, schema and response values.
- **Non-functional:** usability, accessibility smoke checks, responsive/browser compatibility and lightweight response-time observations.
- **Regression / retest:** changed feature and adjacent flows after a fix.
- **Exploratory:** time-boxed charters for edge cases and unexpected states.

## 6. Techniques and tools

Equivalence partitioning, boundary-value analysis, decision tables where rules warrant them, positive/negative tests, risk-based prioritization, exploratory testing and checklist-based review. Proposed tools: browser developer tools, Chrome/Firefox, Postman, Python 3, pytest, Selenium, spreadsheet editor and Git. Use only approved tools and environments; do not perform destructive or load testing against public services.

## 7. Environment and data

See [Test-Environment.md](./Test-Environment.md). Record date, URL, browser/OS, build/version, configuration and account type for each run. Use synthetic values and isolated practice accounts. Never include passwords, tokens, payment details or personal data in committed evidence.

## 8. Entry and exit criteria

**Entry:** scope and expected behaviour reviewed; reachable agreed environment; test data and accounts available; browser/tool versions recorded; high-risk requirements identified; cases reviewed; execution and defect logging locations ready.

**Exit:** planned cases have an explicit final status; critical/high failures are triaged; fixes are retested where available; evidence and defect links are recorded; coverage and residual risks are documented; stakeholders accept open issues or agree follow-up. Targets (for example 100% critical-case execution) must be agreed before the run. No numerical target is claimed by this template.

## 9. Risks and mitigation

| Risk | Impact | Mitigation |
|---|---|---|
| Public demo changes, rate-limits or becomes unavailable | Unreliable/reproducibility limits | Record run context; retry later; mark blocked; retain no unsupported pass claim |
| Requirements or checkout rules unclear | Incorrect expected results | Ask mentor/product owner; label assumptions; defer disputed cases |
| Third-party demo data is shared/reset | Data collision | Use synthetic low-impact data; do not rely on persistence |
| Automated selectors/UI change | Flaky tests | Prefer stable accessible selectors; isolate fixtures; diagnose before changing assertions |
| Sensitive data accidentally used | Privacy/security exposure | Use synthetic data; redact evidence; do not test real payment credentials |
| Time constraints | Coverage gaps | Prioritize authentication, cart and checkout; report untested areas |

## 10. Roles and responsibilities

| Role | Responsibility |
|---|---|
| Junior QA / candidate | Plan, design, execute, record evidence, report defects and risks |
| Mentor / assessor | Confirm programme rubric, review artefacts and coach |
| Product owner / requirements contact | Clarify expected behaviour and risk acceptance |
| Developer / support contact | Diagnose defects, provide builds and fix details |
| Test environment owner | Access, availability, configuration and data reset |

## 11. Deliverables and approvals

Deliverables are the artefacts in this portfolio. Review the final report with the mentor and record approval/date here: **[Reviewer / decision / date]**. Update version history and execution evidence for each real run.

