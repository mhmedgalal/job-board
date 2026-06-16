## 2024-05-15 - [Open Mail Relay in Contact Form]
**Vulnerability:** The contact form logic passed user-supplied input directly as the destination email address list in `send_mail()`, rather than the site admin address. This acts as an open mail relay, enabling attackers to send spam emails through the platform.
**Learning:** In contact forms, user-input emails should strictly represent the "reply-to" address or just be concatenated in the message body, NOT the `recipient_list`.
**Prevention:** Ensure the `recipient_list` in Django's `send_mail` relies strictly on trusted admin addresses from application settings rather than arbitrary user payloads.
