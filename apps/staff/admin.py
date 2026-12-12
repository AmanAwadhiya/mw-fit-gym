from django.contrib import admin
from .models import StaffProfile


@admin.register(StaffProfile)
class StaffProfileAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "role",
        "branch",
        "designation",
        "phone",
        "is_active",
    )
    list_filter = ("role", "branch", "is_active")
    search_fields = (
        "user__username",
        "user__first_name",
        "user__last_name",
        "user__email",
        "phone",
    )
    list_editable = ("is_active",)
    autocomplete_fields = ("user", "branch")
    ordering = ("branch", "role")
