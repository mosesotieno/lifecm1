from django.urls import path
from . import views

app_name = "sermons"

urlpatterns = [
    path("", views.sermon_list, name="list"),
    path("<slug:slug>/", views.sermon_detail, name="detail"),
    path("series/<slug:slug>/", views.series_detail, name="series_detail"),
    path("speakers/<int:pk>/", views.speaker_detail, name="speaker_detail"),
]