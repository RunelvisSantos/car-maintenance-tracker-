from django.urls import path
from . import views


urlpatterns = [
    path("", views.home, name="home"),
    path("add/", views.add_vehicle, name="add_vehicle"),
    path("<int:pk>/edit/", views.edit_vehicle, name="edit_vehicle"),
    path("<int:pk>/delete/", views.delete_vehicle, name="delete_vehicle"),
    path("<int:pk>/", views.vehicle_detail, name="vehicle_detail"),
    path("<int:pk>/services/add/", views.add_service_record, name="add_service_record"),
    path("services/<int:pk>/delete/", views.delete_service_record, name="delete_service_record"),
    path("services/<int:pk>/edit/", views.edit_service, name="edit_service"),
    path("signup/", views.signup, name="signup"),
]