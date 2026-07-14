class Phone():
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price
        
    def __str__(self):
        return f"{self.brand}, {self.model}. Price: {self.price}"
    
phone1 = Phone("Samsung", "S24 Ultra", 124000)
phone2 = Phone("Apple", "13 pro max", 110000)
phone3 = Phone("Realme", "13 pro", 32000)
phone4 = Phone("Redmi", "Note 15", 35000)
phone5 = Phone("Oppo", "Reno 13", 27000)


class Cart():
    def __init__(self,):
        self.cart_list = []
    
    def add_phone(self, phone):
        self.cart_list.append(phone)
        print(f"The {phone.brand}'s {phone.model} added in Cart.")
    
    def total_cost(self):
        total = 0
        for phone in self.cart_list:
            total += phone.price
            
        return f"The Total Cost of cart is {total}"
        
    def most_expensive(self):
        expensive_phone = ""
        expense_cost = 0
        for phone in self.cart_list:
            if phone.price > expense_cost:
                expense_cost = phone.price
                expensive_phone = phone.model
        return f"The Most Expensive Phone is {expensive_phone} costs {expense_cost}"
        
    def affordable_phones(self, budget):
        budget_phone_list = []
        for phone in self.cart_list:
            if phone.price < budget:
                budget_phone_list.append(phone)
        
        return budget_phone_list
            
    def __str__(self):
        return f"{self.cart_list}"
    

cart1 = Cart()
cart1.add_phone(phone1)
cart1.add_phone(phone2)
cart1.add_phone(phone3)
cart1.add_phone(phone4)
cart1.add_phone(phone5)
print(cart1.total_cost())
print(cart1.most_expensive())
cheap_phones = cart1.affordable_phones(budget=50000)

for phone in cheap_phones:
    print(phone.model, phone.brand, phone.price)





