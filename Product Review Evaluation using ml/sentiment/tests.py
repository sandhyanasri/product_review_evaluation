from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse

class AuthenticationTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            password="testpass123"
        )

    def test_login_page_loads(self):
        response = self.client.get('/login/')
        self.assertEqual(response.status_code, 200)

    def test_user_login(self):
        login = self.client.login(
            username="testuser",
            password="testpass123"
        )
        self.assertTrue(login)

    def test_dashboard_requires_login(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 302)  # redirect to login


class SentimentViewTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="tester",
            password="test1234"
        )
        self.client.login(username="tester", password="test1234")

    def test_dashboard_view(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

    def test_single_analysis_page(self):
        response = self.client.get('/single/')
        self.assertEqual(response.status_code, 200)

    def test_batch_page(self):
        response = self.client.get('/batch/')
        self.assertEqual(response.status_code, 200)
