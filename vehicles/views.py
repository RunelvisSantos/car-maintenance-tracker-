from django.shortcuts import render, redirect
from .models import Vehicle
from .forms import VehicleForm


def home(request):
    vehicles = Vehicle.objects.all()
    return render(request, "vehicles/home.html", {"vehicles": vehicles})


def add_vehicle(request):
    if request.method == "POST":
        form = VehicleForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = VehicleForm()
    return render(request, "vehicles/vehicle_form.html", {"form": form})