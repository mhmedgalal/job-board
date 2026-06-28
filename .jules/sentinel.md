## 2024-05-24 - Remove hardcoded Django secret key
**Vulnerability:** A hardcoded Django `SECRET_KEY` was present as a fallback in `project/settings.py` (`django-insecure-u34t+nf9#1$mjel%2eu#8f@o=o0lg9zu*(n-92%enir8y8hz1l`).
**Learning:** Hardcoded default secrets are extremely dangerous and can easily be deployed to production by mistake, allowing an attacker to generate valid sessions, sign cookies, and potentially perform remote code execution (e.g. if pickle is used).
**Prevention:** Instead of using `.get()` with a default value for critical secrets, always use `.environ['SECRET_KEY']` directly so the app crashes conspicuously with a `KeyError` during startup if the environment variable isn't set.
