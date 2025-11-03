from django.urls import path
from .views import AboutView, home_view

urlpatterns = [
    path("", home_view, name="home"),
    path("about/", AboutView.as_view(), name="about"),
]
