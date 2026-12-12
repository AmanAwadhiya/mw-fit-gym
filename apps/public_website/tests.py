from django.test import TestCase
from django.urls import reverse
from .models import Branch

class HomePageTests(TestCase):

    def test_homepage_status_code(self):
        response = self.client.get(reverse("public_website:home"))

        self.assertEqual(response.status_code, 200)

    def test_homepage_template(self):
        response = self.client.get(reverse("public_website:home"))

        self.assertTemplateUsed(response, "public/home.html")

    def test_homepage_contains_gym_name(self):
        response = self.client.get(reverse("public_website:home"))

        self.assertContains(response, "M&WFiT")

    def test_homepage_contains_highlights(self):
        response = self.client.get(reverse("public_website:home"))

        self.assertContains(response, "Modern Equipment")
        self.assertContains(response, "Expert Trainers")
        self.assertContains(response, "Flexible Membership")


class AboutPageTests(TestCase):

    def test_about_page_status_code(self):
        response = self.client.get(reverse("public_website:about"))
        self.assertEqual(response.status_code, 200)

    def test_about_page_template(self):
        response = self.client.get(reverse("public_website:about"))
        self.assertTemplateUsed(response, "public/about.html")

    def test_about_page_content(self):
        response = self.client.get(reverse("public_website:about"))
        self.assertContains(response, "OUR STORY")
        self.assertContains(response, "Our Mission")
        self.assertContains(response, "Our Vision")
        self.assertContains(response, "Discipline")


class BranchPageTests(TestCase):
    def setUp(self):
        self.branch = Branch.objects.create(
            name="M&WFiT Main Branch",
            slug="mwfit-main-branch",
            branch_code="MW001",
            address="Main Road",
            city="Nagpur",
            state="Maharashtra",
            postal_code="440001",
            phone="9876543210",
            facilities="Cardio, Strength Training",
            is_active=True,
        )

    def test_branch_list_page(self):
        response = self.client.get(reverse("branches:branch_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "M&WFiT Main Branch")

    def test_branch_detail_page(self):
        response = self.client.get(
            reverse("branches:branch_detail", args=[self.branch.slug])
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Strength Training")

    def test_inactive_branch_is_not_public(self):
        self.branch.is_active = False
        self.branch.save()
        response = self.client.get(
            reverse("branches:branch_detail", args=[self.branch.slug])
        )
        self.assertEqual(response.status_code, 404)