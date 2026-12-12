from django.db import models
from django.core.validators import MinValueValidator


class MembershipPlan(models.Model):

    DURATION_CHOICES = [
        ("monthly", "Monthly"),
        ("quarterly", "Quarterly"),
        ("half_yearly", "Half Yearly"),
        ("yearly", "Yearly"),
        ("custom", "Custom"),
    ]

    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True)

    description = models.TextField(blank=True)

    duration_type = models.CharField(
        max_length=20, choices=DURATION_CHOICES, default="monthly"
    )

    duration_days = models.PositiveIntegerField(
        default=30, validators=[MinValueValidator(1)]
    )

    price = models.DecimalField(
        max_digits=10, decimal_places=2, validators=[MinValueValidator(0)]
    )

    discount_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        validators=[MinValueValidator(0)],
    )

    benefits = models.TextField(blank=True, help_text="Enter one benefit per line.")

    branches = models.ManyToManyField(
        "branches.Branch", related_name="membership_plans", blank=True
    )

    is_active = models.BooleanField(default=True)

    is_featured = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["price"]
        verbose_name = "Membership Plan"
        verbose_name_plural = "Membership Plans"

    def __str__(self):
        return self.name

    @property
    def final_price(self):
        if self.discount_price is not None:
            return self.discount_price
        return self.price

    @property
    def savings(self):
        if self.discount_price is not None:
            return self.price - self.discount_price
        return 0

    @property
    def benefit_list(self):
        return [
            benefit.strip() for benefit in self.benefits.splitlines() if benefit.strip()
        ]
