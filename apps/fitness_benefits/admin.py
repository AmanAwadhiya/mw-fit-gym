from django.contrib import admin
from .models import FitnessCategory, FitnessBenefit


@admin.register(FitnessCategory)
class FitnessCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "is_active")
    list_filter = ("is_active",)
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}


@admin.register(FitnessBenefit)
class FitnessBenefitAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "category",
        "is_featured",
        "is_active",
        "created_at"
    )
    list_filter = ("category", "is_featured", "is_active")
    search_fields = ("title", "short_description")
    prepopulated_fields = {"slug": ("title",)}
    list_editable = ("is_featured", "is_active")