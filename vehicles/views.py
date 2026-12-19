from django.shortcuts import render, redirect
from .models import Vehicle
from .forms import VehicleForm
from .forms import ServiceRecordForm
from .models import ServiceRecord
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm

@login_required
def home(request):
    vehicles = Vehicle.objects.filter(owner=request.user)
    return render(request, "vehicles/home.html", {"vehicles": vehicles})

@login_required
def add_vehicle(request):
    if request.method == "POST":
        form = VehicleForm(request.POST)
        if form.is_valid():
            vehicle = form.save(commit=False)
            vehicle.owner = request.user
            vehicle.save()
            return redirect("home")
    else:
        form = VehicleForm()
    return render(request, "vehicles/vehicle_form.html", {"form": form})

@login_required
def edit_vehicle(request, pk):
    vehicle = get_object_or_404(Vehicle, pk=pk, owner=request.user)
    if request.method == "POST":
        form = VehicleForm(request.POST, instance=vehicle)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = VehicleForm(instance=vehicle)
    return render(request, "vehicles/vehicle_form.html", {"form": form})

@login_required
def delete_vehicle(request,pk):
    vehicle = get_object_or_404(Vehicle, pk=pk, owner=request.user)
    if request.method == "POST":
        vehicle.delete()
        return redirect("home")
    return render(request, "vehicles/vehicle_confirm_delete.html", {"vehicle": vehicle})

@login_required
def vehicle_detail(request, pk):
    vehicle = get_object_or_404(Vehicle, pk=pk, owner=request.user)
    records = vehicle.service_records.order_by("-service_date")
    return render(
        request, 
        "vehicles/vehicle_detail.html",
        {"vehicle": vehicle, "records": records},
    )

@login_required
def add_service_record(request, pk):
    vehicle = get_object_or_404(Vehicle, pk=pk, owner=request.user)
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

@login_required
def delete_service_record(request, pk):
    record = get_object_or_404(ServiceRecord, pk=pk, vehicle__owner=request.user)
    vehicle = record.vehicle
    if request.method == "POST":
        record.delete()
        return redirect("vehicle_detail", pk=vehicle.pk)
    return render(
        request,
        "vehicles/delete_service_form.html",
        {"record": record, "vehicle": vehicle},
    )

@login_required
def edit_service(request, pk):
    record = get_object_or_404(ServiceRecord, pk=pk, vehicle__owner=request.user)
    vehicle = record.vehicle
    if request.method =="POST":
        form = ServiceRecordForm(request.POST, instance=record)
        if form.is_valid():
            form.save()
            return redirect("vehicle_detail", pk=vehicle.pk)
    else:
        form = ServiceRecordForm(instance=record)
    return render(request, "vehicles/service_record_form.html", {"form": form, "vehicle": vehicle})

def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request,user)
            return redirect("home")
    else:
        form = UserCreationForm()
    return render(request, "registration/signup.html", {"form": form})