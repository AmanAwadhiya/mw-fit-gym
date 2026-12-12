from django.db import models # type: ignore
from urllib.parse import quote_plus

class Branch(models.Model):
    name = models.CharField(max_length=150)
    slug = models.SlugField(unique=True)
    branch_code = models.CharField(max_length=20, unique=True)
    description = models.TextField(blank=True)
    address = models.TextField()
    landmark = models.CharField(max_length=150, blank=True)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=10)
    phone = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    opening_time = models.TimeField(null=True, blank=True)
    closing_time = models.TimeField(null=True, blank=True)
    weekly_off = models.CharField(max_length=50, blank=True)
    facilities = models.TextField(
        blank=True,
        help_text="Enter facilities separated by commas."
    )
    image_url = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["city", "name"]
        verbose_name = "Gym Branch"
        verbose_name_plural = "Gym Branches"

    def __str__(self):
        return f"{self.name} - {self.city}"

    @property
    def full_address(self):
        return ", ".join(
            part for part in [
                self.address,
                self.landmark,
                self.city,
                self.state,
                self.postal_code
            ] if part
        )

    @property
    def maps_url(self):
        return f"https://www.google.com/maps/search/?api=1&query={quote_plus(self.full_address)}"

    @property
    def facility_list(self):
        return [
            item.strip()
            for item in self.facilities.replace("\n", ",").split(",")
            if item.strip()
        ]