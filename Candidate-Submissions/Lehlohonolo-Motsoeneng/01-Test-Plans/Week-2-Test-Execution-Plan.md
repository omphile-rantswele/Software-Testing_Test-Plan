# Week 2 Test Execution Plan

**Candidate:** Lehlohonolo Motsoeneng  
**Project:** PathFinder AI  
**Programme:** CAPACITI Software Testing and Quality Assurance  
**Status:** Partially executed — 9 of 18 cases Pass; 9 remain Not Run  
**Prepared:** 2026-12-10

## 1. Objective

Build on Week 1 by practising repeatable test execution, evidence capture, defect reporting and retesting, regression testing, and introductory unit and integration testing. Record only observed outcomes. This plan is not evidence that a test passed.

## 2. Application and test environment

- Application: React/TypeScript PathFinder AI career-guidance chatbot using TanStack and Supabase.
- Live URL previously used: `https://aim-high-pathways.lovable.app/`.
- Browser used for the latest Week 1 rerun: Chromium 150.0.7871.250 in VS Code Code 1.149.0.
- Authentication, chat and saved-plan cases require an authorized QA account.
- Prefer a dedicated non-production QA environment for tests that create accounts, conversations or saved pathways. Do not use production for destructive or failure-injection tests.
- The Week 2 test-case baseline contains 18 cases; see `03-Test-Cases/Week-2-Test-Cases.csv`.

## 3. Scope

### Included

- Authentication, dashboard and protected-route regressions.
- Conversation creation, chat responses, empty-input validation and history persistence.
- Pathway saving, read-back and UI repeat-save prevention.
- Defect identification, evidence, triage, severity, priority, lifecycle and retest records.
- Regression replay of selected Week 1 scenarios.
- Introductory unit and integration testing where an approved runner and isolated test environment are available.
- Accurate execution records and a QA findings report.

### Excluded

- Penetration, load, performance or AI answer-quality testing.
- Database migrations, schema/RLS changes or destructive data cleanup.
- OAuth configuration changes or tests using an uncontrolled Google account.
- Installing test dependencies or modifying application code without separate approval.

## 4. Entry criteria and safety

1. Confirm the candidate folder and selected test-case revision.
2. Confirm the live or QA environment is available and record its URL.
3. Use only a candidate-authorized QA account. The candidate should enter credentials directly; do not store passwords, tokens, cookies or recovery codes.
4. Confirm any email-confirmation and AI-gateway prerequisites before the relevant tests.
5. Use synthetic, non-sensitive chat content. Identify any test records intentionally created and do not delete production data.
6. For failure-path or integration tests, obtain an isolated QA environment and approved fault-injection method. Never disrupt the live service to force a failure.
7. Record browser/version, date, actual result, status, evidence path and defect ID where applicable.
8. For the 2026-12-10 continuation, the candidate authorized read-only authenticated checks but did not authorize additional live conversation, message or pathway writes. Those data-writing cases remain Not Run.

## 5. Execution method

For each case: verify preconditions, follow the documented steps, compare observations with the expected result, capture genuine evidence, validate the file, and then update the dated execution record. Use:

- **Pass:** observed behavior meets the expected result.
- **Fail:** observed behavior contradicts the expected result; create a reproducible defect report.
- **Blocked:** a genuine access, configuration, account or environment prerequisite prevents completion.
- **Not Run:** no execution was attempted. Leave actual result and evidence empty.

Do not convert a source-code review, a server-start result, or an unverified screenshot into a runtime Pass.

## 6. Defect management

### Lifecycle

`New → Triage → Open → In Progress → Fixed → Retest → Closed`

Use **Reopened** when retest reproduces the defect and **Deferred** only with an owner and rationale. Keep the original defect ID through fix and retest. Close only after evidence shows the expected behavior. Do not create a defect for an unexecuted or blocked test.

### Classification

**Severity describes impact:**

- Critical — core authentication, data integrity or service use is blocked.
- High — a major user workflow is unusable or materially incorrect.
- Medium — a feature has a noticeable functional problem with a workaround.
- Low — minor UI, wording or low-impact behavior issue.

**Priority describes urgency:**

- P1 — address immediately.
- P2 — address in the current release cycle.
- P3 — schedule when capacity allows.
- P4 — optional or low urgency.

Assign severity and priority independently. Do not infer priority from severity alone.

## 7. Introductory unit and integration testing

The inspected `package.json` exposes `dev`, `build`, `build:dev`, `preview`, `lint` and `format`, but no test script; no existing unit/spec test files were found. Build and lint are quality checks, not unit or integration tests. They have not been run as part of preparing this documentation.

- **Unit test exercise:** only proceed when a test runner is approved and available. Select a stable, isolated pure function after code-owner review; test normal, boundary and invalid inputs without Supabase or network access. Do not invent a helper or add a dependency under this plan.
- **Integration test exercise:** only proceed in a dedicated QA environment. Verify an approved application-to-Supabase flow with isolated test data, then verify read-back through the application. Do not run migrations or alter RLS.
- Until prerequisites are available, the corresponding Week 2 cases remain **Not Run**; do not report the unit/integration tier as passed.

## 8. Regression selection

The Week 2 regression register references Week 1 behavior for invalid email, short password, required name, invalid credentials, signed-out route protection, dashboard categories, AI chat, empty-message prevention, pathway saving, session refresh, conversation history, sign-out and repeat-save prevention. Nine of 13 entries are now Pass; four remain Not Run. Executed regression evidence is indexed in `07-Test-Results/Evidence-Index.md`.

## 9. Exit criteria and deliverables

- Every Week 2 case has Pass, Fail, Blocked or Not Run with actual results and evidence for attempted cases.
- Every confirmed failure has a defect record with separate severity and priority.
- Retests are linked to the original defect ID.
- Regression results and remaining risks are summarized.
- Unit/integration testing is reported only if its prerequisites were actually available and tests were executed.
- Deliverables: Week 2 cases, dated execution results, defect-management report, regression records and QA findings report.
