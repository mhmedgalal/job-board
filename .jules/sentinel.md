## 2025-03-08 - Auth Bypass in User Profile Update
**Vulnerability:** The `update_user` API endpoint allowed users to change their password directly without providing their old password, bypassing standard password change security measures.
**Learning:** Generic profile update endpoints should never process sensitive fields like passwords. Allowing passwords to be updated alongside standard profile fields (like first name, last name, email) often bypasses necessary security checks like current password verification.
**Prevention:** Separate password changes into a dedicated endpoint (`change_password`) that explicitly requires and verifies the current password before applying changes. Explicitly reject any attempts to modify passwords through generic profile update endpoints.
