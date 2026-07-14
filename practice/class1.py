class Car():
    def __init__(self, brand, model, speed, fuel):
        self.brand = brand
        self.model = model
        self.speed = speed
        self.fuel = fuel
        
    def car_details(self):
        return f"{self.brand} {self.model} {self.fuel} runs at {self.speed} km/h."
    
    def start(self):
        return  f"{self.brand} {self.model} has started."
    
    def stop(self):
        return f"{self.brand} {self.model} has stopped."
    
    def accelerate(self):
        return f"{self.brand} {self.model} is running at {self.speed} km/h."
    

car1 = Car("Toyota", "Fortuner", 190, "Diesel")
print(car1.car_details())
print(car1.start())
print(car1.stop())
print(car1.accelerate())
print("\n")

car2 = Car("BMW", "M5", 220, "Petrol")
print(car2.car_details())
print(car2.start())
print(car2.stop())
print(car2.accelerate())
print("\n")

car3 = Car("Toyota", "Land Cruiser 300", 200, "Diesel")
print(car3.car_details())
print(car3.start())
print(car3.stop())
print(car3.accelerate())
