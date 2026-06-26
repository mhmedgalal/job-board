from django.test import TestCase, Client
from django.urls import reverse
from django.core import mail
from django.conf import settings
from unittest.mock import patch

class ContactViewTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.contact_url = reverse('contact:contact') # Adjust if the URL name is different

    from django.http import HttpResponse

    @patch('contact.views.render')
    def test_contact_form_sends_email_securely(self, mock_render):
        # Mock render to avoid template rendering issues like NoReverseMatch if base.html expects 'login' URL etc.
        from django.http import HttpResponse
        mock_render.return_value = HttpResponse()

        response = self.client.post(self.contact_url, {
            'subject': 'Test Subject',
            'email': 'attacker@example.com',
            'message': 'This is a test message.'
        })

        # Check that one message was sent
        self.assertEqual(len(mail.outbox), 1)

        email = mail.outbox[0]

        # Verify it does not use the user-provided email as the recipient
        self.assertNotIn('attacker@example.com', email.to)

        # Verify it uses the system email as the recipient
        self.assertEqual(email.to, [settings.DEFAULT_FROM_EMAIL])

        # Verify the user-provided email is in the body
        self.assertIn('attacker@example.com', email.body)
        self.assertIn('This is a test message.', email.body)
