from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient

class UserAPITest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("user", "", "user123")
        self.client = APIClient()

    def test_list_users(self):
        self.client.login(username="user", password="user123")
        res = self.client.get("/api/users/")
        self.assertEqual(res.status_code, 200)

    def test_user_tweets_endpoint(self):
        self.client.login(username="user", password="user123")
        res = self.client.get(f"/api/users/{self.user.id}/tweets/")
        self.assertEqual(res.status_code, 200)
