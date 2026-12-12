from django.urls import path
from . import views

app_name = "fitness_benefits"

urlpatterns = [
    path("", views.benefit_list, name="benefit_list"),
    path("<slug:slug>/", views.benefit_detail, name="benefit_detail"),
]