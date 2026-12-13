from django.db import models

# Create your models here.

class Vehicle(models.Model):
    make = models.CharField(max_length=50)
    model = models.CharField(max_length=50)
    year = models.IntegerField()
    mileage_km = models.IntegerField()

    def __str__(self):
        return f"{self.year} {self.make} {self.model}"

class ServiceType(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class ServiceRecord(models.Model):
    vehicle = models.ForeignKey(
        Vehicle, on_delete=models.CASCADE, related_name="service_records"
    )

    service_type = models.ForeignKey(ServiceType, on_delete=models.PROTECT)
    service_date = models.DateField()
    mileage_km = models.IntegerField()
    cost = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return f"{self.service_type} on {self.service_date}"