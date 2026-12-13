import random

class Vehicle:
    def __init__(self, make, model, year, mileage_km):
        self.make = make
        self.model = model
        self.year = year
        self.mileage_km = mileage_km

    def needs_service(self, last_service_km):
        return self.mileage_km - last_service_km >= 5000

    def describe(self):
        return f"{self.year} {self.make} {self.model}"


car = Vehicle("Toyota", "Corolla", 2015, 120000)


class ServiceRecord:
    def __init__(self, service_type, service_date, mileage_km, cost):
        self.service_type = service_type
        self.service_date = service_date
        self.mileage_km = mileage_km
        self.cost = cost

    def describe(self):
        return f"This is your vehicle's last service: type: {self.service_type} | date: {self.service_date} | mileage at service: {self.mileage_km} | cost: ${self.cost}"

Servicelast = ServiceRecord ("Oil change", "2026-12-11", 115000, 30)

print(car.describe())
print(car.needs_service(112000))
print(Servicelast.describe())

makes = [
    "Suzuki",
    "Toyota",
    "Toyota",
    "Honda",
    "Jeep",
    "Land Rover",
    "BMW",
    "Toyota",
    "Honda",
    "Mazda",
]

models = [
    "Grand Vitara",
    "Land Cruiser",
    "4Runner",
    "Passport TrailSport",
    "Grand Cherokee",
    "Range Rover Evoque",
    "X4 xDrive35i",
    "RAV4",
    "CR-V",
    "CX-5",
]

years = [
    2008,
    2022,
    2013,
    2026,
    2017,
    2015,
    2015,
    2008,
    2020,
    2021,
]

vehicle_created = []

for _ in range (5):
    random_make = random.choice (makes)
    random_model = random.choice (models)
    random_year = random.choice (years)
            
    random_vehicle = f"{random_make} {random_model} {random_year}"
    print(random_vehicle)
    
    vehicle_created.append(random_vehicle)   

print(vehicle_created)
    


