from django.test import TestCase, Client
from django.core import mail
from django.conf import settings
from unittest.mock import patch

class ContactViewTests(TestCase):
    def setUp(self):
        self.client = Client()

    @patch('contact.views.render')
    def test_contact_form_prevents_open_mail_relay(self, mock_render):
        from django.http import HttpResponse
        mock_render.return_value = HttpResponse("Mocked response")
        # Setup test data
        test_email = 'user@example.com'
        test_subject = 'Test Subject'
        test_message = 'Test message body'

        # Send a POST request to the contact view
        response = self.client.post('/contact-us/contact/', {
            'subject': test_subject,
            'email': test_email,
            'message': test_message
        })

        # Check that one message has been sent.
        self.assertEqual(len(mail.outbox), 1)

        # The message should be sent to the default system email, not the user-provided one.
        expected_recipient = getattr(settings, 'DEFAULT_FROM_EMAIL', 'noreply@example.com')
        self.assertEqual(mail.outbox[0].to, [expected_recipient])

        # The subject should match what was provided
        self.assertEqual(mail.outbox[0].subject, test_subject)

        # The user's email should be included in the message body
        self.assertIn(test_email, mail.outbox[0].body)
        self.assertIn(test_message, mail.outbox[0].body)
