from django import forms
from .models import Vehicle
from .models import Vehicle, ServiceRecord


class VehicleForm(forms.ModelForm):
    class Meta:
        model = Vehicle
        fields = ["make", "model", "year", "mileage_km"]



class ServiceRecordForm(forms.ModelForm):
    class Meta:
        model = ServiceRecord
        fields = ["service_type", "service_date", "mileage_km", "cost"]       