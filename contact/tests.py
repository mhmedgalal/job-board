from django.test import TestCase, Client
from django.urls import reverse
from django.core import mail
from django.conf import settings
from unittest.mock import patch
from django.http import HttpResponse

class ContactViewTest(TestCase):
    def setUp(self):
        self.client = Client()

    @patch('contact.views.render')
    def test_contact_post_no_open_relay(self, mock_render):
        # Mock render to avoid template NoReverseMatch errors
        mock_render.return_value = HttpResponse('Success')
        url = reverse('contact:contact')
        data = {
            'subject': 'Test Subject',
            'email': 'attacker@example.com',
            'message': 'This is a test message.'
        }

        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 200)

        self.assertEqual(len(mail.outbox), 1)

        email_message = mail.outbox[0]

        # Check that the email goes to the internal admin/default email, NOT the attacker
        recipient = getattr(settings, 'DEFAULT_FROM_EMAIL', 'noreply@example.com')
        self.assertIn(recipient, email_message.to)
        self.assertNotIn('attacker@example.com', email_message.to)

        # Check that the attacker's email is in the message body
        self.assertIn('attacker@example.com', email_message.body)
        self.assertIn('This is a test message.', email_message.body)
