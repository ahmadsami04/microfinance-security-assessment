# MicroLend Authentication Flow Map

## 1. Assessment Information

- Assessor: Ahmad Sami
- Date: 29 December 2026
- Task: Authentication and session handling review
- Environment: Authorised local Docker staging
- Target: http://lending.test:8080
- Data classification: Fictional sample data only

## 2. Authentication Architecture

MicroLend uses Flask, SQLite and Werkzeug password-hash
verification. Authentication state is maintained through
Flask sessions.

## 3. Authentication Flow Inventory

| Flow | Endpoint | Method | Current status |
|---|---|---|---|
| Login page | /login | GET | Implemented |
| Login submission | /login | POST | Implemented |
| Logout | /logout | POST | Implemented |
| Dashboard | /dashboard | GET | Implemented |
| Registration | Not identified | N/A | Coverage review pending |
| Password reset | Not identified | N/A | Coverage review pending |
| Session reuse | Protected endpoints | GET | Testing pending |

## 4. Login Flow

1. User opens the login page.
2. User submits a username and password.
3. The application retrieves the matching user record.
4. Werkzeug verifies the supplied password against its hash.
5. Successful authentication clears the existing session.
6. The session stores the user ID, username and role.
7. The authenticated user can access the dashboard.

Failed authentication displays a generic invalid username
or password message.

## 5. Logout Flow

1. An authenticated user submits a POST request to /logout.
2. The application clears the session.
3. The user is redirected to the login page.

Whether previously issued session tokens remain valid
requires separate runtime verification.

## 6. Protected Resources

- /dashboard
- /api/borrowers
- /api/borrowers/1
- /api/loans

The login_required decorator is used to protect application
resources.

## 7. Assessment Boundaries

All testing is restricted to the locally owned MicroLend
staging environment under the signed authorisation.

No production systems, real financial institutions,
third-party infrastructure or real borrower records are
included.

## 8. Preliminary Observations

- Password-hash verification is implemented.
- A generic authentication error message is present.
- Session clearing is implemented during login and logout.
- Registration and password reset coverage requires confirmation.
- Cookie attributes, session expiry and token invalidation
  require runtime verification.

These are preliminary source-code observations, not
confirmed security findings.

## 9. Tools

- Burp Suite Community Edition
- curl
- Browser developer tools
- Git
- Visual Studio Code

Burp Proxy connectivity and local target scope were
verified on 29 December 2026.

## 10. Authentication Coverage Verification

Verification date: 31 December 2026

The running Flask application's route inventory was
inspected using the Flask CLI. Application source code
and HTML templates were also reviewed for registration
and password reset functionality.

Results:

- Login: Implemented (GET and POST).
- Logout: Implemented (POST).
- Registration: Not implemented.
- Password reset: Not implemented.

Registration and password reset cannot be functionally
assessed in the current staging implementation.

These are coverage limitations, not confirmed security
vulnerabilities.

Evidence:
[Route Inventory](../../evidence/task-2/route-inventory.txt)
