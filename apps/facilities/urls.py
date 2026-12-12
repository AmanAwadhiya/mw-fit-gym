from django.urls import path
from . import views

app_name = "facilities"

urlpatterns = [
    path("facilities/", views.facility_list, name="facility_list"),
    path("facilities/<slug:slug>/", views.facility_detail, name="facility_detail"),
]
