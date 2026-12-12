from django.urls import path
from . import views

app_name = "enrollments"

urlpatterns = [
    path("join/", views.join_now, name="join_now"),
    path(
        "success/<str:enrollment_id>/",
        views.enrollment_success,
        name="enrollment_success",
    ),
]
