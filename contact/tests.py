from django.test import TestCase
from django.urls import reverse
from django.core import mail
from django.conf import settings

class ContactViewTest(TestCase):
    def test_contact_post_sends_email_to_admin(self):
        url = reverse('contact:contact')
        data = {
            'subject': 'Test Subject',
            'email': 'hacker@example.com',
            'message': 'Test Message'
        }

        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 200)

        self.assertEqual(len(mail.outbox), 1)

        email = mail.outbox[0]
        self.assertEqual(email.subject, 'Test Subject')
        self.assertIn('Message from hacker@example.com:\n\nTest Message', email.body)

        # Verify it goes to the admin email, not the user provided one
        admin_email = settings.EMAIL_HOST_USER if settings.EMAIL_HOST_USER else settings.DEFAULT_FROM_EMAIL
        self.assertEqual(email.to, [admin_email])

        # Verify it wasn't sent to the user
        self.assertNotIn('hacker@example.com', email.to)
