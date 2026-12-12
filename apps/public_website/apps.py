from django.apps import AppConfig # type: ignore


class PublicWebsiteConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.public_website"
    verbose_name = "Public Website"
