from django.contrib import admin
from .models import Offer


@admin.register(Offer)
class OfferAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "coupon_code",
        "discount_type",
        "discount_value",
        "valid_from",
        "valid_until",
        "is_active",
        "is_featured",
    )

    list_filter = (
        "discount_type",
        "is_active",
        "is_featured",
    )

    search_fields = (
        "name",
        "coupon_code",
        "description",
    )

    filter_horizontal = (
        "branches",
        "membership_plans",
    )

    readonly_fields = (
        "usage_count",
        "created_at",
        "updated_at",
    )

    prepopulated_fields = {"slug": ("name",)}

    ordering = ("-created_at",)
