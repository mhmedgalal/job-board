from django.test import TestCase, RequestFactory
from django.conf import settings
from unittest.mock import patch, MagicMock
from contact.views import contact

class ContactViewTests(TestCase):
    def setUp(self):
        self.factory = RequestFactory()

    @patch('contact.views.send_mail')
    @patch('contact.views.render')
    def test_contact_form_prevents_open_mail_relay(self, mock_render, mock_send_mail):
        """
        Test that submitting the contact form sends the email to the internal system
        address and not the user-provided address, to prevent open mail relay.
        """
        mock_render.return_value = MagicMock()

        data = {
            'subject': 'Test Subject',
            'email': 'attacker@example.com',
            'message': 'Test message'
        }

        request = self.factory.post('/contact/', data)
        response = contact(request)

        # Verify render was called
        mock_render.assert_called_once()

        # Verify send_mail was called
        mock_send_mail.assert_called_once()

        # Get args/kwargs from send_mail call
        args, kwargs = mock_send_mail.call_args

        # The recipient list is the 4th positional argument, or in kwargs
        if len(args) >= 4:
            recipient_list = args[3]
        else:
            recipient_list = kwargs.get('recipient_list')

        # Subject should be 'Test Subject'
        if len(args) >= 1:
            self.assertEqual(args[0], 'Test Subject')
        else:
            self.assertEqual(kwargs.get('subject'), 'Test Subject')

        # Message should include the attacker email
        if len(args) >= 2:
            self.assertIn('attacker@example.com', args[1])
        else:
            self.assertIn('attacker@example.com', kwargs.get('message'))

        expected_recipient = getattr(settings, 'DEFAULT_FROM_EMAIL', 'noreply@example.com')

        # Ensure the recipient list contains only the internal email
        self.assertEqual(recipient_list, [expected_recipient])
        self.assertNotIn('attacker@example.com', recipient_list)
