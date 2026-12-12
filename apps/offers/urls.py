from django.urls import path
from . import views

app_name = "offers"

urlpatterns = [
    path("", views.offers_list, name="offers_list"),
]
