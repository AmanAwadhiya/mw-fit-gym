from django.db import models

# Create your models here.


class Facility(models.Model):
    name = models.CharField(max_length=150, unique=True)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    image = models.ImageField(upload_to="facilities/", blank=True, null=True)
    branches = models.ManyToManyField(
        "branches.Branch", related_name="facility_items", blank=True
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Gym Facility"
        verbose_name_plural = "Gym Facilities"

    def __str__(self):
        return self.name
