class Vehicle():
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed
        
    def describe(self):
        return f"{self.brand} runs at {self.speed} kmph."
    
    
class Car(Vehicle):
    def __init__(self, brand, speed, doors):
        super().__init__(brand, speed)
        self.doors = doors
    
    def describe(self):
        return f" {super().describe()} | {self.doors} doors."
    
car1 = Car("Toyota", 120, 4)
print(car1.describe())
