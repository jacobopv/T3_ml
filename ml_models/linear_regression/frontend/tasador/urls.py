from django.urls import path

from . import views

app_name = "tasador"

urlpatterns = [
    path("", views.index, name="index"),
]
