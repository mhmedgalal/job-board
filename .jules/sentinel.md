## 2026-06-26 - Open Mail Relay in Contact Form
**Vulnerability:** The contact form in `contact/views.py` used the user-provided email address directly in the `recipient_list` of `send_mail`. This constitutes an Open Mail Relay vulnerability, allowing attackers to use the application to send spam or malicious emails to arbitrary addresses.
**Learning:** Never use user-provided email addresses directly as the recipient for contact forms or other outbound email functionality.
**Prevention:** Always send contact form emails to an internal, system-defined address (like `settings.DEFAULT_FROM_EMAIL`). Include the user's provided email address within the message body so the receiving team can reply.
