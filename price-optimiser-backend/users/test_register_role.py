from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase

User = get_user_model()


class RegistrationRoleTest(APITestCase):
    """Registration is public, so the role must never come from the request."""

    def test_registration_ignores_role_in_body(self):
        response = self.client.post(
            '/api/users/register/',
            {
                'username': 'escalate',
                'email': 'escalate@example.com',
                'password': 'Str0ngPassw0rd!',
                'role': 'admin',
            },
            format='json',
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        user = User.objects.get(username='escalate')
        self.assertEqual(user.role, 'buyer')

    def test_registration_without_role_defaults_to_buyer(self):
        response = self.client.post(
            '/api/users/register/',
            {
                'username': 'plain',
                'email': 'plain@example.com',
                'password': 'Str0ngPassw0rd!',
            },
            format='json',
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(User.objects.get(username='plain').role, 'buyer')
