"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin  # type: ignore
from django.urls import path, include  # type: ignore
from django.conf import settings  # type: ignore
from django.conf.urls.static import static  # type: ignore

urlpatterns = [
    path("mwfit-control-portal/", admin.site.urls),
    # Public Website
    path("", include("apps.public_website.urls")),
    # Other Modules
    path("", include("apps.branches.urls")),
    path("", include("apps.facilities.urls")),
    path("accounts/", include("apps.accounts.urls")),
    path("", include("apps.staff.urls")),
    path("memberships/", include("apps.memberships.urls")),
    path("offers/", include("apps.offers.urls")),
    path("fitness-benefits/", include("apps.fitness_benefits.urls")),
    path("contact/", include("apps.contact.urls")),
    path("enrollments/", include("apps.enrollments.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
