from django.contrib import admin
from .models import Enrollment


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = (
        "enrollment_id",
        "full_name",
        "email",
        "phone",
        "membership",
        "branch",
        "final_amount",
        "status",
        "created_at",
    )

    list_filter = ("status", "membership", "branch", "created_at")
    search_fields = ("enrollment_id", "full_name", "email", "phone")
    readonly_fields = (
        "enrollment_id",
        "membership_price",
        "discount_amount",
        "final_amount",
        "created_at",
        "updated_at",
    )

    list_editable = ("status",)
    ordering = ("-created_at",)
