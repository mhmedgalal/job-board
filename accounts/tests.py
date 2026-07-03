from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
from django.urls import reverse

class UpdateUserTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='testuser@example.com',
            password='testpassword'
        )
        self.client = APIClient()
        self.client.force_authenticate(user=self.user)
        self.update_user_url = reverse('update_user') # Assuming 'update_user' is the URL name

    def test_update_user_no_password_change(self):
        data = {'first_name': 'NewFirst'}
        response = self.client.patch(self.update_user_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.user.refresh_from_db()
        self.assertEqual(self.user.first_name, 'NewFirst')

    def test_update_user_password_change_rejected(self):
        data = {'password': 'newpassword123'}
        response = self.client.patch(self.update_user_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            response.data,
            {'password': ['Please use the change_password endpoint to update your password.']}
        )
        # Ensure password hasn't changed
        self.user.refresh_from_db()
        self.assertTrue(self.user.check_password('testpassword'))
