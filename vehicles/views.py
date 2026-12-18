from django.shortcuts import render, redirect
from .models import Vehicle
from .forms import VehicleForm
from .forms import ServiceRecordForm
from django.shortcuts import render, redirect, get_object_or_404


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

def edit_vehicle(request, pk):
    vehicle = get_object_or_404(Vehicle, pk=pk)
    if request.method == "POST":
        form = VehicleForm(request.POST, instance=vehicle)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = VehicleForm(instance=vehicle)
    return render(request, "vehicles/vehicle_form.html", {"form": form})

def delete_vehicle(request,pk):
    vehicle = get_object_or_404(Vehicle, pk=pk)
    if request.method == "POST":
        vehicle.delete()
        return redirect("home")
    return render(request, "vehicles/vehicle_confirm_delete.html", {"vehicle": vehicle})

def vehicle_detail(request, pk):
    vehicle = get_object_or_404(Vehicle, pk=pk)
    records = vehicle.service_records.order_by("-service_date")
    return render(
        request, 
        "vehicles/vehicle_detail.html",
        {"vehicle": vehicle, "records": records},
    )

def add_service_record(request, pk):
    vehicle = get_object_or_404(Vehicle, pk=pk)
    if request.method == "POST":
        form = ServiceRecordForm(request.POST)
        if form.is_valid():
            record = form.save(commit=False)
            record.vehicle = vehicle
            record.save()
            return redirect("vehicle_detail", pk=vehicle.pk)
    else:
        form = ServiceRecordForm()
    return render(request, "vehicles/service_record_form.html", {"form": form, "vehicle": vehicle})
