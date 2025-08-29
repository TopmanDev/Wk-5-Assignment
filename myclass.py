# Base Class
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.__battery = battery   # Encapsulation: private attribute

    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")

    def charge(self, amount):
        self.__battery += amount
        if self.__battery > 100:
            self.__battery = 100
        print(f"Battery charged to {self.__battery}%")

    def battery_status(self):
        print(f"Battery level: {self.__battery}%")

# Derived Class (Inheritance)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, cooling_system):
        super().__init__(brand, model, storage, battery)
        self.cooling_system = cooling_system

    def play_game(self, game):
        print(f"Playing {game} on {self.brand} {self.model} with {self.cooling_system} cooling system!")

# Create objects
phone1 = Smartphone("Xiaomi", "Redmi Note 11 Pro", "256GB", 80)
phone2 = GamingPhone("Xiaomi", "Redmi Note 14 Pro", "512GB", 90, "Liquid Cooling")

# Test methods
phone1.call("08123456789")
phone1.charge(15)
phone1.battery_status()

print("----")

phone2.play_game("DLS25")
phone2.charge(20)
phone2.battery_status()


# Polymorphism Example

class Vehicle:
    def move(self):
        print("Vehicle is moving...")

class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing 🚤")

# Test polymorphism
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()