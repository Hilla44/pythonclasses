# Base class Vehicle
class Vehicle:
    def move(self):
        print("The vehicle moves")

# Car class inherits Vehicle and overrides move()
class Car(Vehicle):
    def move(self):
        print("Driving my Mercedez")

# Plane class inherits Vehicle and overrides move()
class Plane(Vehicle):
    def move(self):
        print("Flying to Thailand✈️")

# Bicycle class inherits Vehicle and overrides move()
class Bicycle(Vehicle):
    def move(self):
        print("Pedaling in Amsterderm🚲")

# Test polymorphism
vehicles = [Car(), Plane(), Bicycle()]

for v in vehicles:
    v.move()
