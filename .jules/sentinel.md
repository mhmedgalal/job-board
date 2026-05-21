## 2024-05-21 - Open Mail Relay in Contact Form
**Vulnerability:** The contact form allowed user-supplied email addresses to be the direct recipient of sent emails (Open Mail Relay vulnerability).
**Learning:** In standard contact forms, developers may mistakenly put the user's input email in the recipient list rather than using it as the 'Reply-To' or inside the body text. This could allow attackers to use the application to send spam/phishing messages to arbitrary targets.
**Prevention:** Always hardcode internal notification emails (e.g., `settings.EMAIL_HOST_USER` or `settings.DEFAULT_FROM_EMAIL`) in the recipient list when a form is meant for site administrators. Include the user's email within the body of the message.
