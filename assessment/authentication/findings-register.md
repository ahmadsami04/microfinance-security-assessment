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

Four security findings have been recorded with
supporting evidence and documented limitations.
Severity classifications remain provisional.

| Severity | Recorded findings |
|---|---:|
| Critical | 0 |
| High | 0 |
| Medium | 2 |
| Low | 2 |
| Informational | 0 |
| Total | 4 |

Severity classifications remain provisional and account
for the limitations of the local staging environment.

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
| AUTH-F02 | Insufficient session timeout controls | Medium (provisional) | [AUTH-E05](../../evidence/task-2/evidence-index.md) | Increased exposure from prolonged sessions | Implement idle and absolute session timeouts | Open |
| AUTH-F03 | Missing Secure cookie attribute | Low (deployment-dependent) | [AUTH-E04](../../evidence/task-2/evidence-index.md) | Session confidentiality risk in production | Enforce HTTPS and Secure cookies | Open |
| AUTH-F04 | Insufficient CSRF protection | Low (provisional) | [AUTH-E07](../../evidence/task-2/evidence-index.md) | Unintended session termination | Implement framework-supported CSRF protection | Open |

## Additional Security Observations

### AUTH-F02: Insufficient Session Timeout Controls

- Test ID: AUTH-T07
- Severity: Medium (provisional)
- Status: Open

#### Evidence

- [Evidence index](../../evidence/task-2/evidence-index.md)

The configured Flask session lifetime is 31 days.
No application-specific inactivity timeout was identified.
Subsequent authenticated dashboard access returned HTTP 200.

#### Impact

An excessively long session validity period increases
the potential exposure associated with compromised sessions.

#### Recommended Fix

Implement risk-appropriate idle and absolute session
timeouts and server-side session invalidation.

#### Limitation

The actual 31-day expiration period was not experimentally
verified.

### AUTH-F03: Missing Secure Cookie Attribute

- Test ID: AUTH-T06
- Severity: Low (deployment-dependent)
- Status: Open

#### Evidence

- [Evidence index](../../evidence/task-2/evidence-index.md)

The captured login response confirms that HttpOnly and
SameSite=Lax are present, while Secure is absent.

#### Impact

Without the Secure attribute, session cookies are not
restricted to HTTPS transmission. This is a production
deployment concern; the local laboratory uses HTTP by design.

#### Recommended Fix

Require HTTPS and enable Secure session cookies in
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

## AUTH-F04: Insufficient CSRF Protection

- Test ID: AUTH-T10
- Evidence ID: AUTH-E07
- Date: 2 January 2027
- Severity: Low (provisional)
- Classification: CWE-352
- Status: Open

### Description

Explicit CSRF protection was not identified during
source-code review. Runtime assessment produced a
logout redirect and session cookie deletion.

### Evidence

[Evidence register](../../evidence/task-2/evidence-index.md)

### Impact

Unintended logout can disrupt an authenticated
user's session.

### Recommended Fix

Implement framework-supported CSRF protection
for all state-changing requests. Retain SameSite
cookie protection as an additional security layer.

### Limitations

Testing was restricted to the authorised local
staging environment. Server-side session revocation,
financial data modification and account takeover
were not demonstrated.
