from django.urls import path
from .views import login_view, register, index_view, logout_view


urlpatterns = [
    path("", index_view, name="index"),
    path("login/", login_view, name="login"),
    path("register/", register, name="register"),
    path("logout/", logout_view, name="logout")
]
