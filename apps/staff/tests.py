from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from apps.branches.models import Branch
from .models import StaffProfile


class StaffProfileTests(TestCase):
    def setUp(self):
        self.branch = Branch.objects.create(
            name="M&WFiT Main Branch",
            slug="mwfit-main",
            branch_code="MW001",
            address="Main Road",
            city="Nagpur",
            state="Maharashtra",
            postal_code="440001",
            phone="9876543210",
        )
        self.user = User.objects.create_user(
            username="branchmanager", password="TestPassword123"
        )

    def test_create_staff_profile(self):
        profile = StaffProfile.objects.create(
            user=self.user,
            role="manager",
            branch=self.branch,
            designation="Branch Manager",
        )
        self.assertEqual(profile.role, "manager")
        self.assertEqual(profile.branch, self.branch)

    def test_staff_dashboard_requires_login(self):
        response = self.client.get(reverse("staff:dashboard"))
        self.assertEqual(response.status_code, 302)

    def test_staff_dashboard_displays_branch(self):
        StaffProfile.objects.create(
            user=self.user,
            role="staff",
            branch=self.branch,
        )
        self.client.login(username="branchmanager", password="TestPassword123")
        response = self.client.get(reverse("staff:dashboard"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Nagpur")

    def test_inactive_staff_cannot_access_dashboard(self):
        StaffProfile.objects.create(
            user=self.user,
            role="staff",
            branch=self.branch,
            is_active=False,
        )
        self.client.login(username="branchmanager", password="TestPassword123")
        response = self.client.get(reverse("staff:dashboard"))
        self.assertEqual(response.status_code, 403)
