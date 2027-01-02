# Task 2 Evidence Index

## Assessment Details

- Application: MicroLend
- Assessor: Ahmad Sami
- Date initiated: 29 December 2026
- Target: http://lending.test:8080
- Environment: Local authorised staging

## Evidence Structure

- requests/: Sanitised HTTP requests
- responses/: Sanitised HTTP responses
- screenshots/: Supporting visual evidence

## Evidence Register

| Evidence ID | Test ID | Description | Request | Response | Date |
|---|---|---|---|---|---|
| AUTH-E01 | AUTH-T03 | Invalid credentials rejected | [Request](requests/AUTH-T03-invalid-login.txt) | [Response](responses/AUTH-T03-invalid-login.txt) | 31 December 2026 |
| AUTH-E02 | AUTH-T05 | Unknown username rejected with consistent error message | [Request](requests/AUTH-T05-unknown-user.txt) | [Response](responses/AUTH-T05-unknown-user.txt) | 31 December 2026 |
| AUTH-E03 | AUTH-T04 | No visible throttling within five failed login attempts | [Request](requests/AUTH-T04-rate-limiting.txt) | [Response](responses/AUTH-T04-rate-limiting.txt) | 1 January 2027 |
| AUTH-E04 | AUTH-T06 | HttpOnly and SameSite=Lax present; Secure absent | [Request](requests/AUTH-T06-cookie-attributes.txt) | [Response](responses/AUTH-T06-cookie-attributes.txt) | 1 January 2027 |
| AUTH-E05 | AUTH-T07 | Session lifetime configuration reviewed; subsequent authenticated dashboard access returned HTTP 200 | [Request](requests/AUTH-T07-session-timeout.txt) | [Response](responses/AUTH-T07-session-timeout.txt) | 1 January 2027 |
| AUTH-E06 | AUTH-T08 | Normal logout and subsequent login redirect verified | N/A | [Screenshot](screenshots/AUTH-T08-logout-verification.png) | 2 January 2027 |
| AUTH-E07 | AUTH-T10 | Logout redirect and session cookie deletion observed | [Request](requests/AUTH-T10-csrf.txt) | [Response](responses/AUTH-T10-csrf.txt) | 2 January 2027 |

Supporting screenshot: [AUTH-T10 Verification](screenshots/AUTH-T10-csrf-verification.png)

Authentication baseline evidence has been collected.
Four security findings have been recorded with
supporting evidence and documented limitations.
Severity classifications remain provisional.

## Evidence Handling

All published evidence must contain fictional sample
data only.

Passwords, secret keys and reusable session tokens
must be redacted before committing evidence.

Raw sensitive captures must not be uploaded to GitHub.

## Scope Confirmation

All assessment activity is restricted to the authorised
MicroLend staging environment.

No external systems are included.
