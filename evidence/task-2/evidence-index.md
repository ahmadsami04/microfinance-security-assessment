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

Authentication baseline evidence has been collected.
No security vulnerabilities have been confirmed yet.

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
