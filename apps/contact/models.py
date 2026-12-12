from django.db import models


class Enquiry(models.Model):
    ENQUIRY_TYPES = [
        ("membership", "Membership"),
        ("pricing", "Pricing"),
        ("facilities", "Facilities"),
        ("personal_training", "Personal Training"),
        ("general", "General Enquiry"),
        ("complaint", "Complaint"),
        ("other", "Other"),
    ]

    STATUS_CHOICES = [
        ("new", "New"),
        ("in_progress", "In Progress"),
        ("resolved", "Resolved"),
        ("closed", "Closed"),
    ]

    name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    enquiry_type = models.CharField(
        max_length=30,
        choices=ENQUIRY_TYPES,
        default="general"
    )
    subject = models.CharField(max_length=200)
    message = models.TextField()
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="new"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} - {self.subject}"
