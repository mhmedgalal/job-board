## 2024-05-24 - Fix Open Mail Relay in Contact Form
**Vulnerability:** The contact form allowed user-supplied email addresses to be passed directly to the `recipient_list` in Django's `send_mail` function.
**Learning:** This implementation allows an attacker to send arbitrary messages to arbitrary emails through the application's email server (Open Mail Relay vulnerability), potentially leading to spam, phishing, and IP blacklisting.
**Prevention:** Never use user-supplied email addresses in the `recipient_list` of `send_mail` for system-generated outbound messages. Always use an internal, controlled system address (e.g., `settings.DEFAULT_FROM_EMAIL`) and put the user's email inside the email body instead.
