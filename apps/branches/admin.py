from django.contrib import admin # type: ignore
from .models import Branch

@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "branch_code",
        "city",
        "phone",
        "is_active",
    )
    list_filter = ("is_active", "city", "state")
    search_fields = ("name", "branch_code", "city", "address")
    prepopulated_fields = {"slug": ("name",)}
    list_editable = ("is_active",)
    ordering = ("city", "name")