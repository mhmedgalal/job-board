## 2024-05-18 - Fix Open Mail Relay in Contact Form
**Vulnerability:** The contact form allowed user-provided emails to be used directly in the `recipient_list` of `send_mail`.
**Learning:** Using user input directly as email recipients enables Open Mail Relay attacks, where attackers can use the application to send spam or phishing emails.
**Prevention:** Never use user-provided email addresses directly in the `recipient_list` of `send_mail`. Always use an internal system address (e.g., `settings.DEFAULT_FROM_EMAIL`) and place the user's email in the message body.
