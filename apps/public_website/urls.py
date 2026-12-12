from django.urls import path  # type: ignore
from . import views

app_name = "public_website"

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    # path("facilities/", views.facilities_page, name="facilities"),
]
