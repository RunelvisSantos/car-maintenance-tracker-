from django.shortcuts import render


def home(request):
    return render(request, "vehicles/home.html")
# Create your views here.
from django.http import HttpResponse


def home(request):
    return HttpResponse("Welcome to the garage")
