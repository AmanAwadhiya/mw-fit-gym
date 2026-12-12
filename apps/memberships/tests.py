from django.test import TestCase
from django.urls import reverse
from .models import MembershipPlan


class MembershipPlanModelTest(TestCase):

    def setUp(self):
        self.plan = MembershipPlan.objects.create(
            name="Monthly Plan",
            slug="monthly-plan",
            description="Monthly gym membership",
            duration_type="monthly",
            duration_days=30,
            price=1500,
            discount_price=1200,
            benefits="Gym Access\nLocker Facility\nCardio Training",
            is_active=True,
        )

    def test_membership_creation(self):
        self.assertEqual(self.plan.name, "Monthly Plan")

    def test_final_price(self):
        self.assertEqual(self.plan.final_price, 1200)

    def test_savings(self):
        self.assertEqual(self.plan.savings, 300)

    def test_benefit_list(self):
        self.assertEqual(
            self.plan.benefit_list,
            [
                "Gym Access",
                "Locker Facility",
                "Cardio Training",
            ],
        )

    def test_membership_without_discount(self):
        self.plan.discount_price = None
        self.assertEqual(self.plan.final_price, 1500)


class MembershipViewTest(TestCase):

    def setUp(self):
        self.plan = MembershipPlan.objects.create(
            name="Quarterly Plan",
            slug="quarterly-plan",
            description="Quarterly membership",
            duration_type="quarterly",
            duration_days=90,
            price=4000,
            is_active=True,
        )

    def test_membership_list_page(self):
        response = self.client.get(reverse("memberships:membership_list"))
        self.assertEqual(response.status_code, 200)

    def test_membership_detail_page(self):
        response = self.client.get(
            reverse("memberships:membership_detail", kwargs={"slug": "quarterly-plan"})
        )
        self.assertEqual(response.status_code, 200)

    def test_inactive_plan_not_displayed(self):
        self.plan.is_active = False
        self.plan.save()

        response = self.client.get(reverse("memberships:membership_list"))

        self.assertNotContains(response, "Quarterly Plan")
