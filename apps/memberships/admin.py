from django.contrib import admin
from .models import MembershipPlan


@admin.register(MembershipPlan)
class MembershipPlanAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "duration_type",
        "duration_days",
        "price",
        "discount_price",
        "is_featured",
        "is_active",
    )

    list_filter = (
        "duration_type",
        "is_active",
        "is_featured",
        "branches",
    )

    search_fields = (
        "name",
        "description",
    )

    prepopulated_fields = {"slug": ("name",)}

    filter_horizontal = ("branches",)

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    fieldsets = (
        (
            "Basic Information",
            {
                "fields": (
                    "name",
                    "slug",
                    "description",
                )
            },
        ),
        (
            "Pricing and Duration",
            {
                "fields": (
                    "duration_type",
                    "duration_days",
                    "price",
                    "discount_price",
                )
            },
        ),
        ("Plan Benefits", {"fields": ("benefits",)}),
        ("Branch Availability", {"fields": ("branches",)}),
        (
            "Plan Settings",
            {
                "fields": (
                    "is_active",
                    "is_featured",
                )
            },
        ),
        (
            "Timestamps",
            {
                "fields": (
                    "created_at",
                    "updated_at",
                ),
                "classes": ("collapse",),
            },
        ),
    )

    ordering = ("price",)
