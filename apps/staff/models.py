from django.conf import settings
from django.db import models
from django.core.exceptions import ValidationError


class StaffProfile(models.Model):
    ROLE_CHOICES = [
        ("manager", "Branch Manager"),
        ("staff", "Staff"),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="staff_profile"
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="staff")
    branch = models.ForeignKey(
        "branches.Branch", on_delete=models.PROTECT, related_name="staff_members"
    )
    designation = models.CharField(max_length=100, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    joining_date = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["user__first_name", "user__username"]
        verbose_name = "Staff Profile"
        verbose_name_plural = "Staff Profiles"

    def clean(self):
        super().clean()

        if self.user_id and self.user.is_superuser:
            raise ValidationError(
                {"user": "A Gym Owner superuser cannot have a staff profile."}
            )

    def __str__(self):
        return f"{self.user.get_full_name() or self.user.username} - {self.get_role_display()}"
