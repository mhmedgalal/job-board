from django.test import TestCase
from django.urls import reverse
from django.core import mail
from django.conf import settings
from unittest.mock import patch
from django.http import HttpResponse

class ContactViewTests(TestCase):
    @patch('contact.views.render')
    def test_contact_form_sends_to_admin_not_user(self, mock_render):
        """
        Test that submitting the contact form sends an email to the admin
        (DEFAULT_FROM_EMAIL) and not the user-provided email address,
        preventing Open Mail Relay.
        """
        mock_render.return_value = HttpResponse('OK')
        user_email = 'hacker@example.com'
        data = {
            'subject': 'Test Subject',
            'email': user_email,
            'message': 'Test Message'
        }

        response = self.client.post(reverse('contact:contact'), data)
        self.assertEqual(response.status_code, 200)

        # Verify exactly one email was sent
        self.assertEqual(len(mail.outbox), 1)
        sent_mail = mail.outbox[0]

        # 🛡️ Verify the email was sent to DEFAULT_FROM_EMAIL, not the user's email
        expected_recipient = getattr(settings, 'DEFAULT_FROM_EMAIL', 'admin@example.com')
        self.assertIn(expected_recipient, sent_mail.to)
        self.assertNotIn(user_email, sent_mail.to)

        # Verify the user's email is in the message body
        self.assertIn(user_email, sent_mail.body)
