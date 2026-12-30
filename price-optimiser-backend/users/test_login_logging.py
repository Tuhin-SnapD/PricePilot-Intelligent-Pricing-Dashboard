from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status

User = get_user_model()


class LoginLoggingTest(APITestCase):
    """A successful login must not write any part of a token to the log."""

    def setUp(self):
        self.user = User.objects.create_user(
            username='logger', email='logger@example.com', password='Str0ngPassw0rd!'
        )

    def test_login_logs_no_token_material(self):
        with self.assertLogs('users.views', level='INFO') as captured:
            response = self.client.post(
                '/api/users/login/',
                {'username': 'logger', 'password': 'Str0ngPassw0rd!'},
                format='json',
            )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        access = response.data['access']
        refresh = response.data['refresh']
        logs = "\n".join(captured.output)
        self.assertNotIn(access[:20], logs)
        self.assertNotIn(refresh[:20], logs)
