# MicroLend - Microfinance Security Assessment

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Flask](https://img.shields.io/badge/Framework-Flask-green)
![Docker](https://img.shields.io/badge/Environment-Docker-blue)
![Database](https://img.shields.io/badge/Database-SQLite-lightblue)
![Data](https://img.shields.io/badge/Data-Fictional-orange)
![Task](https://img.shields.io/badge/Task%201-Implemented-brightgreen)

## 1. Project Overview

MicroLend is a simulated microfinance lending platform developed as part of the Ezitech Advanced Cybersecurity Internship.

The project is based on Ezitech industry case study CS-501 and provides a controlled staging environment for assessing authentication, session handling, access control, API security, secrets management and logging.

- **Author:** Ahmad Sami
- **Client:** Ezitech
- **Official project period:** 26 December 2026 to 18 January 2027
- **Authorised assessment period:** 27 December 2026 to 18 January 2027
- **Functional verification date:** 28 December 2026
- **Environment:** Local Docker staging laboratory

## Task 2 - Assessment Verification Guide

The assessment uses an authorised local Docker
environment and fictional accounts.

### Developer Review Steps

1. Start the local staging environment using
   `docker compose up -d`.
2. Confirm application availability using the
   `/api/health` endpoint.
3. Review the authentication test plan.
4. Review each finding, its expected and observed
   behaviour, and its documented limitations.
5. Compare the sanitised HTTP requests and responses
   linked in the evidence index.
6. Review the recommended security controls and
   verify them during the remediation phase.

### Authentication Security Findings

| Finding | Severity | Evidence | Impact | Suggested Fix |
|---|---|---|---|---|
| AUTH-F01: Insufficient login rate limiting | Medium | [AUTH-E03](evidence/task-2/evidence-index.md) | Increased password guessing risk | Rate limiting and progressive delays |
| AUTH-F02: Insufficient session timeout controls | Medium | [AUTH-E05](evidence/task-2/evidence-index.md) | Prolonged session exposure | Idle and absolute session timeouts |
| AUTH-F03: Missing Secure cookie attribute | Low | [AUTH-E04](evidence/task-2/evidence-index.md) | Production session confidentiality risk | HTTPS and Secure cookies |
| AUTH-F04: Insufficient CSRF protection | Low | [AUTH-E07](evidence/task-2/evidence-index.md) | Unintended logout | Framework-supported CSRF protection |

All severity ratings are provisional.

### Developer Verification Results

- AUTH-F01: Five failed login attempts returned HTTP 200 without visible throttling.
- AUTH-F02: Runtime configuration reported a 31-day session lifetime. Actual expiration threshold remains unverified.
- AUTH-F03: Login response contained HttpOnly and SameSite=Lax but lacked the Secure attribute. Local HTTP is intentional.
- AUTH-F04: Laboratory assessment returned HTTP 302, redirected to login and instructed the browser to delete the session cookie.

Sanitised HTTP evidence and supporting screenshots
are available in evidence/task-2/.

### Assessment Documents

- [Authentication Test Plan](assessment/authentication/test-plan.md)
- [Four Security Findings](assessment/authentication/findings-register.md)
- [HTTP Evidence Register](evidence/task-2/evidence-index.md)

All four findings include documented impacts,
recommended fixes and assessment limitations.

## 2. Sample Data and Ethical Statement

**All data is generated sample data. No real person or system is involved.**

All borrower names, identity references, email addresses, bank references, loans and repayment records are fictional and generated for educational purposes.

No real customer records, financial credentials or national identity numbers are used.

The application is restricted to a locally owned and authorised laboratory. It must not be exposed to the public internet.

## 3. Scope and Authorisation

The dated and signed assessment authorisation was established on 27 December 2026 and committed before any security testing.

- [Scope and Authorisation Statement](governance/scope-and-authorisation.md)
- Initial Git commit: `44ef2a6`
- Authorised domain: `lending.test`
- Local endpoint: `127.0.0.1:8080`

All assessment activities must remain within the documented scope.

## 4. Technology Stack

| Component | Technology |
|---|---|
| Backend | Python 3.12 and Flask |
| Application server | Gunicorn |
| Database | SQLite |
| Sample data | Faker |
| Frontend | HTML, CSS and Jinja2 |
| Containerisation | Docker and Docker Compose |
| Development environment | WSL2 Ubuntu 24.04 |
| Version control | Git and GitHub |

## 5. Project Structure

```text
microfinance-security-assessment/
├── app/
│   ├── main.py
│   ├── database.py
│   ├── templates/
│   └── static/
├── governance/
│   └── scope-and-authorisation.md
├── scripts/
│   └── generate_sample_data.py
├── evidence/
├── Dockerfile
├── compose.yaml
├── requirements.txt
├── .dockerignore
├── .gitignore
└── README.md
```

## 6. Installation and Setup

### Prerequisites

- Git
- Python 3
- Docker Desktop or Docker Engine
- Docker Compose
- A web browser

For Windows users, enable Docker Desktop integration with WSL2.

### Clone the repository

```bash
git clone https://github.com/ahmadsami04/microfinance-security-assessment.git
cd microfinance-security-assessment
```

### Generate local credentials

Run the following command from the project directory:

```bash
python3 - <<'PY'
from pathlib import Path
import secrets

path = Path(".env")

if path.exists():
    print(".env already exists.")
else:
    path.write_text(
        "SECRET_KEY=" + secrets.token_hex(32) + "\n"
        "LAB_PASSWORD=" + secrets.token_urlsafe(18) + "\n"
    )
    path.chmod(0o600)
    print("Local credentials generated.")
PY
```

The `.env` file is excluded from Git and the Docker build context. Never publish its contents.

### Build and start the application

```bash
docker compose up --build -d
```

### Verify the container

```bash
docker compose ps
docker compose logs --tail=50 lending
```

The sample database is generated automatically during the first container startup.

## 7. Local Domain Configuration

Add the following entry to the hosts file on the computer running the browser:

```text
127.0.0.1 lending.test
```

Windows hosts file:

```text
C:\Windows\System32\drivers\etc\hosts
```

Linux hosts file:

```text
/etc/hosts
```

Administrator privileges may be required.

Open the application at:

- http://lending.test:8080
- http://127.0.0.1:8080

The Docker port is bound to the local loopback interface only.

## 8. Laboratory Accounts

| Username | Role |
|---|---|
| admin | Administrator |
| officer1 | Loan officer |
| officer2 | Loan officer |
| borrower001 | Borrower |
| borrower002 | Borrower |

Borrower accounts range from borrower001 to borrower050.

The initial laboratory password is generated locally and stored in `.env`.

To retrieve it privately:

```bash
grep '^LAB_PASSWORD=' .env | cut -d= -f2-
```

Do not share this password or include it in evidence screenshots.

## 9. JSON API Endpoints

| Endpoint | Method | Purpose |
|---|---|---|
| /api/health | GET | Application health |
| /api/borrowers | GET | Visible borrower records |
| /api/borrowers/1 | GET | Individual borrower record |
| /api/loans | GET | Visible loan records |

Borrower and loan endpoints require an authenticated session.

Health verification:

```bash
curl http://127.0.0.1:8080/api/health
```

Expected response:

```json
{
  "environment": "local staging",
  "sample_data": true,
  "status": "ok"
}
```

## 10. Generated Sample Dataset

| Record type | Verified count |
|---|---:|
| User accounts | 53 |
| Borrower profiles | 50 |
| Loans | 50 |
| Repayments | 100 |
| Borrowers marked as fictional | 50 |

The sample-data generator is available at:

[scripts/generate_sample_data.py](scripts/generate_sample_data.py)

The generated SQLite database persists in a Docker volume and is not committed to Git.

## 11. Functional Verification

Basic functional verification was performed on 28 December 2026.

| Verification | Result |
|---|---|
| Docker application startup | Passed |
| Local lending.test domain | Passed |
| Administrator login | Passed |
| Administrator dashboard - 50 borrowers | Passed |
| Borrower login | Passed |
| Borrower dashboard - own record | Passed |
| Borrower JSON API | Passed |
| API health endpoint | Passed |
| Database record counts | Passed |

These are basic staging functionality checks, not a comprehensive security assessment.

## 12. Evidence Index

### Administrator Dashboard

![Administrator Dashboard](evidence/admin-dashboard.png)

### Borrower Dashboard

![Borrower Dashboard](evidence/borrower-dashboard.png)

### Borrower JSON API

![Borrower API](evidence/borrower-api.png)

### API Health

![API Health](evidence/api-health.png)

### Database Verification

![Database Verification](evidence/database-verification.png)

## 13. Stop and Restart

Stop the staging environment:

```bash
docker compose down
```

Restart the staging environment:

```bash
docker compose up -d
```

The generated database is retained between restarts.

To reset the fictional dataset completely:

```bash
docker compose down -v
docker compose up --build -d
```

Warning: the reset command deletes the local laboratory database volume. Preserve any required assessment evidence before resetting.

## 14. Technical Decisions and Limitations

| Decision | Reason |
|---|---|
| Flask and SQLite | Lightweight and reproducible laboratory |
| Docker | Consistent application environment |
| Local loopback binding | Restricts direct external access |
| Fictional sample records | Avoids real personal data |
| Random local credentials | Avoids publishing actual credentials |
| Three user roles | Supports later access-control assessment |

Current limitations:

- The staging application uses local HTTP rather than HTTPS.
- Sample accounts initially share one laboratory password.
- The platform is a small simulated implementation, not a production lending system.
- Comprehensive security testing and remediation are reserved for subsequent tasks.

### Task 2: Authentication and Session Handling Review

The assessment was conducted within the authorised
local staging environment using fictional sample data.

Four security findings were recorded:

| Finding | Severity |
|---|---|
| AUTH-F01: Insufficient login rate limiting | Medium |
| AUTH-F02: Insufficient session timeout controls | Medium |
| AUTH-F03: Missing Secure cookie attribute | Low |
| AUTH-F04: Insufficient CSRF protection | Low |

Severity classifications remain provisional.

The assessment includes documented evidence,
security impacts, remediation recommendations
and testing limitations.

- [Test Plan](assessment/authentication/test-plan.md)
- [Findings Register](assessment/authentication/findings-register.md)
- [Evidence Index](evidence/task-2/evidence-index.md)

### Assessment Documentation

- [Authentication flow map](assessment/authentication/flow-map.md)
- [Authentication test plan](assessment/authentication/test-plan.md)
- [Findings register](assessment/authentication/findings-register.md)
- [Evidence index](evidence/task-2/evidence-index.md)

### Assessment Summary

- Login validation and generic error handling verified.
- Login rate limiting concern documented.
- Session cookie configuration reviewed.
- Session lifetime controls assessed.
- Normal logout behaviour verified.
- CSRF protection reviewed.
- Password hashing identified.

### Limitations

Actual session expiration thresholds, server-side session
revocation and CSRF exploitability remain unverified.

Recommendations include appropriate session timeouts,
login rate limiting, HTTPS enforcement and framework-
supported CSRF protection.

No external or production systems were assessed.

Task 2 assessment documentation is prepared, with final
findings classification and submission review pending.

## 16. Project Roadmap

- [x] Task 1: Scope, authorisation and staging environment
- [x] Task 2: Authentication and session handling review
- [ ] Task 3: Authorisation and API injection testing
- [ ] Task 4: Secrets, Git history and logging review
- [ ] Task 5: Prioritised remediation and repeatable checks
- [ ] Task 6: Security review, handover and walkthrough

## 17. Author

**Ahmad Sami**

Ezitech Advanced Cybersecurity Internship

December 2026 - January 2027
