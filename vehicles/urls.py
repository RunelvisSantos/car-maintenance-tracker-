from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("add/", views.add_vehicle, name="add_vehicle"),
    path("<int:pk>/edit/", views.edit_vehicle, name="edit_vehicle"),
]