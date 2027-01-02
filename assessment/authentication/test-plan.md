# MicroLend Authentication and Session Test Plan

## 1. Assessment Details

- Assessor: Ahmad Sami
- Prepared: 29 December 2026
- Task: Authentication and session handling review
- Target: http://lending.test:8080
- Environment: Authorised local Docker staging
- Baseline commit: 3ec582c
- Data: Generated fictional sample data only

## 2. Objective

Evaluate authentication and session handling controls,
identify reproducible security weaknesses and recommend
practical remediation based on demonstrated impact.

## 3. Testing Scope

Testing is restricted to the locally owned MicroLend
staging application and its authorised resources.

Refer to the signed authorisation:
[Scope and Authorisation](../../governance/scope-and-authorisation.md)

No external websites, production systems or real customer
accounts will be tested.

## 4. Test Cases

| ID | Test area | Objective | Status |
|---|---|---|---|
| AUTH-T01 | Registration | Confirm feature availability and controls | Not implemented |
| AUTH-T02 | Password reset | Confirm feature availability and controls | Not implemented |
| AUTH-T03 | Login validation | Verify valid and invalid authentication behaviour | Passed - valid credentials accepted and invalid credentials rejected |
| AUTH-T04 | Rate limiting | Assess protection against repeated failed logins | Finding recorded - AUTH-F01 |
| AUTH-T05 | Error handling | Review authentication error consistency | Visible error consistency passed |
| AUTH-T06 | Cookie attributes | Review Secure, HttpOnly and SameSite settings | Finding recorded - AUTH-F03 (deployment-dependent) |
| AUTH-T07 | Session expiration | Assess session lifetime controls | Finding recorded - AUTH-F02; actual expiration threshold unverified |
| AUTH-T08 | Logout | Verify session termination | Pass - normal logout and dashboard access restriction verified |
| AUTH-T09 | Token reuse | Assess invalidation of previously issued sessions | Not verified - server-side revocation recommended |
| AUTH-T10 | CSRF protection | Review authentication-related request protection | Finding recorded - AUTH-F04 (provisional) |
| AUTH-T11 | Password management | Review sample account credential handling | Source reviewed - password hashing implemented |

## 5. Evidence Requirements

Each confirmed finding must include:

- Unique finding identifier.
- Assessment date and affected endpoint.
- Exact HTTP request and response, with secrets redacted.
- Expected and observed behaviour.
- Reproduction instructions.
- Demonstrated attacker impact.
- Severity with justification.
- Recommended remediation.

## 6. Severity Principles

Severity will be based on demonstrated attacker gains,
required prerequisites, affected information and realistic
business impact.

Missing controls will not automatically be classified
as critical vulnerabilities.

Unimplemented features will be documented as coverage
limitations unless a security weakness is demonstrated.

## 7. Evidence Safety

Passwords, session cookies, secret keys and reusable
authentication tokens must not be published.

Only sanitised evidence will be committed to GitHub.

## 8. Tools

- Burp Suite Community Edition
- curl
- Browser developer tools
- Git
- Visual Studio Code

## 9. Completion Criteria

- At least four genuine, evidence-supported findings.
- Reproducible request and response evidence.
- Findings register with impact and suggested fixes.
- Reproduction instructions accessible from the README.
- All testing remains within the authorised staging copy.

## 10. Current Status

Preparation and preliminary source-code inspection
completed on 29 December 2026.

Security testing and finding validation are pending.

## 11. Day 2 Authentication Review Results

Date: 31 December 2026

- AUTH-T01: Registration not implemented.
- AUTH-T02: Password reset not implemented.
- AUTH-T03: Valid and invalid login behaviour verified.
- AUTH-T05: Generic error messages are consistent.

Successful authentication returned HTTP 302, followed
by HTTP 200 for the authenticated dashboard.

Response timing, rate limiting, cookie security,
session expiration and token invalidation remain
subject to further assessment.

No security vulnerabilities have been confirmed yet.

## 12. Day 3 Authentication Review Results

Date: 1 January 2027

- AUTH-T04: Five failed login attempts completed.
- No visible rate limiting or lockout was observed.
- Source-code and HTTP evidence collected.
- Finding AUTH-F01 recorded with provisional Medium severity.
- Response delays and higher thresholds were not tested.
- AUTH-T06: HttpOnly and SameSite=Lax verified.
- Secure attribute absent in the HTTP-only local laboratory.
- HTTPS and Secure cookies recommended for production.
- Sanitised HTTP evidence preserved as AUTH-E04.
- AUTH-T07: Flask default session lifetime of 31 days verified.
- No application-specific idle timeout observed.
- Subsequent authenticated dashboard access returned HTTP 200.
- Configuration, source-code and sanitised HTTP evidence preserved.
- Explicit idle and absolute session timeouts recommended.
- Actual expiration threshold remains unverified.

## 13. Day 4 Authentication Review Results

Date: 2 January 2027

- AUTH-T08: Normal logout verified successfully.
- Subsequent dashboard access redirected to login.
- Source-code and screenshot evidence preserved.
- Server-side session revocation remains unverified.
- Recommendation: enforce server-side session invalidation
  and appropriate session expiration controls.
- AUTH-T10: Explicit CSRF protection was not identified
  during source-code review.
- SameSite=Lax provides partial protection.
- Recommend framework-supported CSRF protection for
  state-changing requests.
- Runtime exploitability has not been established.
- AUTH-T11: Password hashing identified during source review.
- AUTH-T09: Server-side session revocation remains unverified.
- Password hashing is an existing positive security control.

## 14. CSRF Runtime Validation

Test ID: AUTH-T10
Environment: Authorised local staging
Expected result: Unintended state-changing requests rejected.

Actual result: HTTP 302 redirect to the login page.
The response instructed the browser to delete the
session cookie using Max-Age=0.

Evidence:
- Sanitised HTTP request and response.
- Screenshot of the resulting login page.

Limitation: Server-side session revocation was
not independently verified.

Recommendation: Implement framework-supported
CSRF protection for state-changing requests.

Finding status: Runtime behaviour observed;
Finding status: AUTH-F04 recorded with provisional
Low severity.

### Supervisor Clarification

Date: 2 January 2027

- SameSite=Lax provides partial CSRF protection.
- Same-site and cross-site requests must be distinguished.
- Validation must remain within the authorised laboratory.
- Record the actual HTTP response and session outcome.
- Do not classify CSRF as confirmed without runtime evidence.
- Recommend explicit CSRF protection for state-changing requests.
