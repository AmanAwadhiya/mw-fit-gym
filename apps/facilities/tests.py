from django.test import TestCase
from django.urls import reverse
from apps.branches.models import Branch
from .models import Facility


class FacilityTests(TestCase):

    def setUp(self):
        self.branch = Branch.objects.create(
            name="M&WFiT Nagpur",
            slug="mwfit-nagpur",
            branch_code="NGP01",
            address="Main Road",
            city="Nagpur",
            state="Maharashtra",
            postal_code="440001",
            phone="9876543210",
            facilities="Old Gym Facility",
        )

        self.facility = Facility.objects.create(
            name="Cardio Zone",
            slug="cardio-zone",
            description="Modern cardio equipment",
            is_active=True,
        )

        self.facility.branches.add(self.branch)

    def test_facility_creation(self):
        self.assertEqual(self.facility.name, "Cardio Zone")

    def test_branch_assignment(self):
        self.assertIn(self.branch, self.facility.branches.all())

    def test_facility_list_page(self):
        response = self.client.get(reverse("facilities:facility_list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Cardio Zone")

    def test_inactive_facility_hidden(self):
        self.facility.is_active = False
        self.facility.save()

        response = self.client.get(reverse("facilities:facility_list"))

        self.assertNotContains(response, "Cardio Zone")

    def test_facility_detail_page(self):
        response = self.client.get(
            reverse("facilities:facility_detail", kwargs={"slug": "cardio-zone"})
        )

        self.assertEqual(response.status_code, 200)
