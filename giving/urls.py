from django.urls import path
from . import views

app_name = "giving"

urlpatterns = [
    path("", views.donate, name="donate"),
    path("pending/<uuid:reference>/", views.pending, name="pending"),
    path("thank-you/<uuid:reference>/", views.thank_you, name="thank_you"),
    path("mpesa/callback/", views.mpesa_callback, name="mpesa_callback"),
]