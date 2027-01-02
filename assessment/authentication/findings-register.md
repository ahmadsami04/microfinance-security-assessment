# Authentication and Session Handling Findings Register

## Assessment Information

- Assessor: Ahmad Sami
- Application: MicroLend
- Target: http://lending.test:8080
- Environment: Authorised local staging
- Assessment started: 29 December 2026
- Status: In progress

## Findings Summary

| Finding ID | Finding | Severity | Evidence | Attacker impact | Suggested fix | Status |
|---|---|---|---|---|---|---|

No security findings have been confirmed at this stage.

## Severity Distribution

| Severity | Confirmed findings |
|---|---:|
| Critical | 0 |
| High | 0 |
| Medium | 1 |
| Low | 0 |
| Informational | 0 |

## Assessment Principles

Findings will be ranked according to demonstrated
security impact rather than automated scanner ratings.

Every confirmed finding will include reproducible
evidence, attacker impact and a recommended fix.

## Coverage Limitations

Registration and password reset implementation
remain subject to confirmation.

## Evidence Index

[Task 2 Evidence Index](../../evidence/task-2/evidence-index.md)

## AUTH-F01: Insufficient Login Rate Limiting

- Test ID: AUTH-T04
- Date: 1 January 2027
- Severity: Medium (provisional)
- Classification: CWE-307
- Status: Open
- Affected endpoint: POST /login

### Description

The login function contains no observed rate limiting
or failed-attempt tracking mechanism.

Five consecutive unsuccessful login attempts returned
HTTP 200 with identical response lengths and no visible
lockout or throttling warning.

### Impact

An attacker could potentially perform repeated password
guessing attempts, increasing the risk of account compromise.

### Evidence

- [Source review](../../evidence/task-2/login-source-review.txt)
- [HTTP request](../../evidence/task-2/requests/AUTH-T04-rate-limiting.txt)
- [HTTP response](../../evidence/task-2/responses/AUTH-T04-rate-limiting.txt)
- [Burp screenshot](../../evidence/task-2/screenshots/AUTH-T04-rate-limiting.png)

### Recommended Remediation

Implement server-side rate limiting, progressive delays
and failed-login monitoring.

### Limitations

Testing was limited to five unsuccessful attempts against
a fictional account in the authorised local staging
environment. Unlimited attempts were not demonstrated,
and response delays were not measured.

## Findings Summary Table

| Finding ID | Finding | Severity | Evidence | Impact | Suggested Fix | Status |
|---|---|---|---|---|---|---|
| AUTH-F01 | Insufficient login rate limiting | Medium (provisional) | [Evidence](../../evidence/task-2/screenshots/AUTH-T04-rate-limiting.png) | Increased exposure to password guessing | Server-side rate limiting and progressive delays | Open |

## Additional Security Observations

### Session Timeout Controls

The application uses Flask's default 31-day signed-cookie
lifetime. No application-specific inactivity timeout was
identified. Actual expiration behaviour remains unverified.

Recommendation: Implement risk-appropriate idle and
absolute session timeouts.

### Secure Cookie Configuration

HttpOnly and SameSite=Lax were verified. The Secure
attribute is disabled in the HTTP-only local laboratory.

Recommendation: Require HTTPS and Secure cookies in
production environments.

### CSRF Protection

Explicit CSRF protection was not identified during
source review. Runtime exploitability was not established.

Recommendation: Implement framework-supported CSRF
protection for state-changing requests.

## Assessment Limitations

Normal logout and password hashing are positive controls.
Server-side session revocation remains unverified.
All assessment activities were restricted to the authorised
local staging environment using fictional data.
