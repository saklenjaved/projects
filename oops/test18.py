class Vehicle():
    def __init__(self, brand, speed, price):
        self.brand = brand
        self.speed = speed
        self.price = price
        
    def describe(self):
        return f"{self.brand} runs at {self.speed} kmph. It's price is {self.price}"
    
v1 = Vehicle("Toyota", 180, 5500000)
v2 = Vehicle("XUV700", 200, 250000)
# print(v1.describe())


class Car(Vehicle):
    def __init__(self, brand, speed, price, doors, fuel_type):
        super().__init__(brand, speed, price)
        self.doors = doors
        self.fuel_type = fuel_type
        
    def describe(self):
        return f"{super().describe()} | {self.doors} doors."

c1 = Car("Toyota", 180, 5500000, 5, "Petrol")
# print(c1.describe())


class Bike(Vehicle):
    def __init__(self, brand, speed, price, type):
        super().__init__(brand, speed, price)
        self.type = type
        
    def describe(self):
        return f"{super().describe()} | Type: {self.type}"
    

b1 = Bike("Royal Enfield", 140, 300000, "Cruiser")
# print(b1.describe())


class Truck(Vehicle):
    def __init__(self, brand, speed, price, payload_capacity):
        super().__init__(brand, speed, price)
        self.payload_capacity = payload_capacity
        
    def describe(self):
        return f"{super().describe()} | Payload Capacity: {self.payload_capacity}"
    
    
t1 = Truck("BharatBenz", 180, 5000000, "50 Tons")
# print(t1.describe())


class ShowRoom():
    def __init__(self, name):
        self.name = name
        self.inventory_list = []

    def add_vehicle(self, vehicle):
        self.inventory_list.append(vehicle)
        return f"{vehicle.brand} added in Inventory list of Showroom: {self.name}"
    
    def vehicles_under_budget(self, budget):
        budget_list = []
        for vehicle in self.inventory_list:
            if vehicle.price < budget:
                budget_list.append(vehicle)
            
        return budget_list
    
    def most_expensive(self):
        expensive_vehicle = ""
        expense_price = 0
        for vehicle in self.inventory_list:
            if vehicle.price > expense_price:
                expense_price = vehicle.price
                expensive_vehicle = vehicle.brand
            
        return f"Expensive Vehicle is: {expensive_vehicle}, It's price is: {expense_price}"
    
    # def __str__(self):
        # return f"Showroom: {self.name} | {self.most_expensive()} | "
    
    def __str__(self):
        result = f"\nShowroom: {self.name}\n"
        
        for vehicle in self.inventory_list:
            result += str(vehicle)
    
        return result
        
showroom1 = ShowRoom("ABC Showroom")
print(showroom1.add_vehicle(v1))
print(showroom1.add_vehicle(v2))
print(showroom1.add_vehicle(c1))
print(showroom1.add_vehicle(b1))
print(showroom1.add_vehicle(t1))

print(showroom1.most_expensive())

cheap_vehicle = showroom1.vehicles_under_budget(budget=100000000)

for vehicle in cheap_vehicle:
    print(vehicle.brand, vehicle.price)

print(showroom1)