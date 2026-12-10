# Week 1 Test Plan

## Document Details

- Candidate: Lehlohonolo Motsoeneng
- Project: PathFinder AI
- Document: Week 1 Test Plan
- Testing phase: Week 1 - Fundamentals and Manual Testing
- Status: Execution complete with limitations
- Execution status: Historical ledger 7 Pass / 13 Blocked; latest full rerun 17 Pass / 3 Blocked; authentication follow-up 2 Pass / 1 Fail. Current per-case disposition: 19 Pass / 1 Fail.

The original execution ledger remains unchanged. The dated rerun and authentication follow-up are separate records. TC-W1-019 has one confirmed Low/P3 defect (W1-BUG-001). Google OAuth callback/session completion remains unverified, and the TC-W1-003 confirmation notice was not present in the screenshot because it expired before capture. See the [final QA completion and submission-readiness report](../07-Test-Results/Final-QA-Completion-and-Submission-Readiness-Report-20261210.md) and [Week 1 evidence reconciliation](../07-Test-Results/Week-1-Evidence-Reconciliation-20261210.md).

## 1. Test Objective

To verify the core user-facing behaviour of the PathFinder AI chatbot through structured manual test scenarios. Testing will focus on authentication, protected navigation, conversation creation, chat interaction, saved plans and basic form validation.

## 2. Scope

### In Scope

- User registration
- User sign-in
- Google sign-in entry point
- Protected route redirection
- Dashboard category selection
- Conversation creation
- AI chat form submission
- Quick chat options
- Saved pathways
- Plans page
- Sign-out behaviour
- Basic positive and negative validation
- Display and navigation errors
- Session refresh behaviour
- Existing conversation history persistence
- Repeat-save behaviour in a displayed pathway card

### Out of Scope

- Load and performance testing
- Automated test implementation
- REST API collection creation
- Real-time third-party AI-provider availability
- Security penetration testing
- E-commerce checkout workflows
- Database schema or Row Level Security modifications
- AI answer quality scoring

> The current workspace contains a career-guidance chatbot rather than an e-commerce application. E-commerce-specific registration, shopping cart and checkout scenarios are outside this project unless an e-commerce application is later supplied.
>
> Google sign-in, email confirmation, account creation, Supabase session persistence and AI responses are configuration-dependent. A test may remain Blocked when the required external configuration or test account is unavailable.
>
> The plan does not include runtime behaviour until it is observed in the application.

## 3. Test Items

- Landing page
- Authentication page
- Dashboard
- Chat page
- Saved plans page
- Supabase authentication and conversation data
- AI chat server function

## 4. Test Approach

1. Verify manual UI behaviour using supported desktop and mobile browser sizes.
2. Use dedicated test accounts where possible.
3. Record actual results only after executing each test.
4. Capture screenshots or short screen recordings as evidence.
5. Log reproducible defects with severity and priority.
6. Retest affected tests after defects are resolved.

Tests will use positive, negative and boundary conditions. This plan does not assume successful application behaviour without evidence.

## 5. Entry Criteria

- The application is available locally or through a stable test URL.
- Supabase configuration is available.
- Test data is prepared.
- The tester can capture screenshots or videos.
- The tester has documented user roles and expected behaviour.

## 6. Exit Criteria

- Minimum 15 Week 1 test cases are documented.
- All planned tests have a final status of Pass, Fail or Blocked.
- Blocking defects are documented with reproducible steps.
- Evidence links or filenames are recorded.
- Test summary and outstanding risks are reported.

## 7. Test Environment

- Operating system: Windows
- Development framework: React and TypeScript with Vite/TanStack
- Backend: Supabase
- Recommended browser automation: Cypress
- Manual validation browsers: Chromium-based browser and at least one additional browser where possible
- Browser name and version must be recorded for every executed test
- Test URL and environment must be recorded
- Supabase and Lovable AI configuration must be documented as available or unavailable

## 8. Test Data

Use unique test accounts and values that do not contain real passwords or sensitive personal information.

Examples:

- Valid test email: `qa.candidate+test1@example.com`
- Invalid email: `invalid-email`
- Short password: `123`
- Valid password: a strong test-only password generated for the test environment
- Test name: `QA Test User`
- Test province: `Gauteng`

Registration uses an HTML email field, a required name field and a password field with `minLength=6`. These checks do not prove that the Supabase authentication provider allows a particular password policy. Use a test-only confirmed account for sign-in testing.

Do not use `example.com` when email confirmation is expected unless the test address can receive mail. Confirm the email settings in the target Supabase project before executing account-creation tests.

Unique test accounts must be created for repeated account-registration testing. AI chat test data must not contain passwords or confidential information.

## 9. Risks

- External AI responses may vary.
- Email confirmation settings may prevent immediate sign-in.
- Supabase credentials or network access may be unavailable.
- The test environment may be shared and contain existing data.
- Browser cache or local session state may affect repeated tests.

## 10. Defect Severity and Priority

### Severity

- Critical: Blocks authentication, data creation or core application use.
- High: Major feature is unusable or produces incorrect saved data.
- Medium: Feature works with a noticeable but avoidable issue.
- Low: Minor visual or text issue with limited functional impact.

### Priority

- P1: Fix immediately.
- P2: Fix in the current release cycle.
- P3: Fix when capacity allows.
- P4: Optional improvement.

## 11. Deliverables

- Professional test plan
- Minimum 15 detailed test cases
- Manual test execution evidence
- Initial defect log
- Week 1 summary
