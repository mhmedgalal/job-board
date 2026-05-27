import json
from unittest.mock import patch
from django.test import TestCase, RequestFactory
from django.contrib.auth.models import User
from django.core import mail
from accounts.models import Profile
from accounts.view_api import get_current_host, forgot_password
from django.conf import settings

class AccountsTests(TestCase):
    def setUp(self):
        self.factory = RequestFactory()
        self.user = User.objects.create_user(username='testuser', email='test@example.com', password='testpassword123')

    def test_get_current_host_with_frontend_url(self):
        with patch.object(settings, 'FRONTEND_URL', 'https://safe-frontend.com'):
            request = self.factory.get('/')
            host = get_current_host(request)
            self.assertEqual(host, 'https://safe-frontend.com/')

    def test_get_current_host_with_frontend_url_slash(self):
        with patch.object(settings, 'FRONTEND_URL', 'https://safe-frontend.com/'):
            request = self.factory.get('/')
            host = get_current_host(request)
            self.assertEqual(host, 'https://safe-frontend.com/')

    def test_get_current_host_fallback(self):
        with patch.object(settings, 'FRONTEND_URL', None):
            request = self.factory.get('/')
            request.META['HTTP_HOST'] = 'malicious.com'
            host = get_current_host(request)
            self.assertEqual(host, 'http://malicious.com/')
