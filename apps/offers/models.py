from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone
from django.utils.text import slugify


class Offer(models.Model):
    DISCOUNT_TYPES = [
        ("percentage", "Percentage"),
        ("fixed", "Fixed Amount"),
    ]

    name = models.CharField(max_length=150)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField()
    coupon_code = models.CharField(max_length=30, unique=True, blank=True)

    discount_type = models.CharField(
        max_length=20, choices=DISCOUNT_TYPES, default="percentage"
    )
    discount_value = models.DecimalField(max_digits=10, decimal_places=2)

    branches = models.ManyToManyField(
        "branches.Branch", related_name="offers", blank=True
    )
    membership_plans = models.ManyToManyField(
        "memberships.MembershipPlan", related_name="offers", blank=True
    )

    valid_from = models.DateTimeField()
    valid_until = models.DateTimeField()

    max_uses = models.PositiveIntegerField(null=True, blank=True)
    usage_count = models.PositiveIntegerField(default=0)

    is_active = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-is_featured", "-created_at"]
        verbose_name = "Offer"
        verbose_name_plural = "Offers"

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def clean(self):
        if self.discount_value <= 0:
            raise ValidationError(
                {"discount_value": "Discount must be greater than zero."}
            )

        if self.discount_type == "percentage" and self.discount_value > 100:
            raise ValidationError(
                {"discount_value": "Percentage discount cannot exceed 100%."}
            )

        if self.valid_until <= self.valid_from:
            raise ValidationError(
                {"valid_until": "Expiry must be after the start date."}
            )

        if self.max_uses is not None and self.usage_count > self.max_uses:
            raise ValidationError(
                {"max_uses": "Maximum usage cannot be less than current usage."}
            )

    @property
    def is_available(self):
        now = timezone.now()

        return (
            self.is_active
            and self.valid_from <= now <= self.valid_until
            and (self.max_uses is None or self.usage_count < self.max_uses)
        )

    @property
    def discount_display(self):
        value = format(self.discount_value.normalize(), 'f')

        if self.discount_type == "percentage":
            return f"{value}% OFF"

        return f"₹{value} OFF"
