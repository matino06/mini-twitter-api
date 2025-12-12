from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from .models import Tweet

class TweetAPITest(TestCase):
    def setUp(self):
        self.admin = User.objects.create_superuser("admin", "", "admin123")
        self.user = User.objects.create_user("user", "", "user123")
        self.client = APIClient()

    def test_create_tweet(self):
        self.client.login(username="user", password="user123")
        res = self.client.post("/api/tweets/", {"content": "hello!"})
        self.assertEqual(res.status_code, 201)

    def test_list_tweets(self):
        self.client.login(username="user", password="user123")
        Tweet.objects.create(author=self.user, content="test")
        res = self.client.get("/api/tweets/")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(len(res.data), 1)

    def test_edit_own_tweet(self):
        self.client.login(username="user", password="user123")
        t = Tweet.objects.create(author=self.user, content="old")
        res = self.client.put(f"/api/tweets/{t.id}/", {"content": "new"})
        self.assertEqual(res.status_code, 200)

    def test_edit_someone_elses_tweet_fails(self):
        self.client.login(username="user", password="user123")
        t = Tweet.objects.create(author=self.admin, content="admin tweet")
        res = self.client.put(f"/api/tweets/{t.id}/", {"content": "hack"})
        self.assertEqual(res.status_code, 403)

    def test_admin_can_delete_any_tweet(self):
        self.client.login(username="admin", password="admin123")
        t = Tweet.objects.create(author=self.user, content="bye")
        res = self.client.delete(f"/api/tweets/{t.id}/")
        self.assertEqual(res.status_code, 204)
