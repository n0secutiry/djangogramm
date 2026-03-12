from django.urls import path

from . import views


urlpatterns = [
    path("register/", views.register, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("profile/", views.profile_view, name="profile"),
    path("edit_profile/", views.profile_update_view, name="edit_profile"),
    path("change_password/", views.change_password_view, name="change_password"),
]