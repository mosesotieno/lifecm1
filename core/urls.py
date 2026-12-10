from django.urls import path
from . import views

app_name = "core"

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("campuses/", views.campus_list, name="campus_list"),
    path("campuses/<slug:slug>/", views.campus_detail, name="campus_detail"),
    path("ministries/", views.ministry_list, name="ministry_list"),
    path("ministries/<slug:slug>/", views.ministry_detail, name="ministry_detail"),
    path("contact/", views.contact, name="contact"),
]