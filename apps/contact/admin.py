from django.contrib import admin
from .models import Enquiry


@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "email",
        "phone",
        "enquiry_type",
        "status",
        "created_at",
    )

    list_filter = (
        "status",
        "enquiry_type",
        "created_at",
    )

    search_fields = (
        "name",
        "email",
        "phone",
        "subject",
    )

    list_editable = ("status",)

    readonly_fields = ("created_at", "updated_at")
