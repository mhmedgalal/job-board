## 2025-05-20 - Open Mail Relay in contact view
**Vulnerability:** Contact view uses unvalidated user input as email sender, acting as an open mail relay
**Learning:** Sending email to any user-provided address with arbitrary subject/message without validating the sender allows spam/phishing from the application's domain.
**Prevention:** Use a fixed DEFAULT_FROM_EMAIL to send emails, and don't allow unvalidated user input to control recipient addresses.
