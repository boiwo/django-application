# core/urls.py
from django.contrib import admin
from django.urls import path, include
from core.views import home

urlpatterns = [
    path("", home, name="home"),  # root welcome page
    path("admin/", admin.site.urls),  # Django admin
    path("api/auth/", include("accounts.urls")),  # Auth app routes
]
