from django.contrib import admin
from .models import Facility

# Register your models here.


@admin.register(Facility)
class FacilityAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "is_active",
        "created_at",
    )

    list_filter = (
        "is_active",
        "branches",
    )

    search_fields = (
        "name",
        "description",
    )

    prepopulated_fields = {"slug": ("name",)}

    filter_horizontal = ("branches",)
    list_editable = ("is_active",)
    ordering = ("name",)
