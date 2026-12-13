from django.shortcuts import render
from .models import Vehicle


def home(request):
    vehicles = Vehicle.objects.all()
    return render(request, "vehicles/home.html", {"vehicles": vehicles})