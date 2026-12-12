from django.urls import path
from . import views

app_name = "staff"

urlpatterns = [
    path("staff/dashboard/", views.dashboard, name="dashboard"),
]