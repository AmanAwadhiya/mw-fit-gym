from django.urls import path # type: ignore
from . import views

app_name = "branches"

urlpatterns = [
    path("branches/", views.branch_list, name="branch_list"),
    path("branches/<slug:slug>/", views.branch_detail, name="branch_detail"),
]