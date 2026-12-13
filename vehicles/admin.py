from django.contrib import admin

# Register your models here.

from django.contrib import admin
from .models import Vehicle, ServiceType, ServiceRecord

admin.site.register(Vehicle)
admin.site.register(ServiceType)
admin.site.register(ServiceRecord)
