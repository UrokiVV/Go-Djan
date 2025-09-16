# accounts/urls.py

from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from .views import register, profile, edit_profile

urlpatterns = [
    path("register/", register, name="register"),
    path("login/", LoginView.as_view(template_name="accounts/login.html"), name="login"),
    # logout разрешаем по GET и задаем перенаправление
    #  path("logout/", LogoutView.as_view(next_page="index"), name="logout"),
    # path("logout/", LogoutView.as_view(), name="logout"),

    # logout по POST (безопасный вариант)
    path("logout/", LogoutView.as_view(template_name="accounts/logout.html"), name="logout"),

    path("profile/", profile, name="profile"),
    path("edit/", edit_profile, name="edit_profile"),
]
