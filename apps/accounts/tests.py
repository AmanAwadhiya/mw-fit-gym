from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse


class AccountsTests(TestCase):
    def test_login_page_loads(self):
        response = self.client.get(reverse("accounts:login"))
        self.assertEqual(response.status_code, 200)

    def test_owner_redirects_to_owner_dashboard(self):
        User.objects.create_superuser(
            username="owner", email="owner@example.com", password="TestPassword123"
        )
        self.client.login(username="owner", password="TestPassword123")
        response = self.client.get(reverse("accounts:dashboard"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Gym Owner Dashboard")
