# Security Assessment Scope and Authorisation

## 1. Assessment Details

- **Project:** Security Assessment of a Microfinance Lending Platform
- **Reference:** Ezitech Case Study CS-501
- **Assessment owner:** Ahmad Sami
- **Authorisation date:** 27 December 2026
- **Assessment period:** 27 December 2026 to 18 January 2027
- **Environment:** Isolated local staging laboratory

## 2. Assessment Objective

Assess a simulated microfinance lending platform, identify security weaknesses, collect reproducible evidence and develop a prioritised remediation plan.

## 3. Systems In Scope

| Asset | Description |
|---|---|
| lending.test | Local staging domain |
| 127.0.0.1:8080 | Local application endpoint |
| Web application | Login and lending dashboard |
| JSON API | Borrower and loan operations |
| SQLite database | Generated fictional records |
| Docker container | Locally owned staging environment |
| Project repository | Locally owned application source code |

All assessment targets must be owned and controlled by the assessment owner.

## 4. Authorised Activities

- Authentication and session handling review.
- Application and API authorisation review.
- Controlled input validation and injection testing.
- Source code and Git history review.
- Secrets management and logging review.
- Remediation verification and regression testing.

All activities are restricted to the defined local laboratory.

## 5. Out-of-Scope Activities

- Real microfinance platforms and financial institutions.
- Production systems and third-party infrastructure.
- Real borrower accounts or personal information.
- Public websites and external API endpoints.
- Denial-of-service or destructive testing.
- Social engineering and phishing.
- Testing systems without explicit authorisation.

## 6. Data Handling

All borrower records, identity references, financial details and repayment histories will be generated fictional sample data.

No real customer information, bank credentials or national identity numbers will be collected or used.

Evidence must not contain real credentials or personal information.

## 7. Rules of Engagement

1. No security testing before this authorisation is reviewed, approved and committed.
2. All testing must remain within the local laboratory.
3. The staging application must not be publicly exposed.
4. Stop testing if an unexpected external connection or real data is discovered.
5. Document findings with reproducible evidence.
6. Record and approve any scope changes before performing additional testing.
7. Restrict application access to the local loopback interface.
8. Use only generated sample data throughout the assessment.

## 8. Authorisation and Sign-Off

I confirm that I own and control the local staging environment defined in this document.

I authorise security assessment activities only within the boundaries specified above.

This authorisation does not extend to Ezitech's production systems or any third-party infrastructure.

- **Authorised by:** Ahmad Sami
- **Role:** Laboratory owner and security assessment intern
- **Signature:** Ahmad Sami
- **Date:** 27 December 2026

---

End of Scope and Authorisation Statement.
