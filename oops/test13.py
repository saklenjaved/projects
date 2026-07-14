class Vehicle():
    def __init__(self, brand, top_speed):
        self.brand = brand
        self.top_speed = top_speed
    
    def describe(self):
        return f"This {self.brand} Vehicle's top speed is {self.top_speed}"
    
class Car(Vehicle):
    def __init__(self, brand, top_speed, doors):
        super().__init__(brand, top_speed)
        self.doors = doors
    
    def describe(self):
        return f"{super().describe()} | {self.doors} doors."

vehicle1 = Car("Toyota", "120 kmph", 4)
print(vehicle1.describe())


class Bike(Vehicle):
    def __init__(self, brand, top_speed, type):
        super().__init__(brand, top_speed)
        self.type = type
        
    def describe(self):
        return f"{super().describe()} | {self.type} Type"

vehicle2 = Bike("Pulser", 140, "Sport")
print(vehicle2.describe())