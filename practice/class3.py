class Product():
    def __init__(self, product_name, price):
        self.product_name = product_name
        self.price = price
    
    def __str__(self):
        return f"Product: {self.product_name} | Price: {self.price}"
    
product1 = Product("Chair", 500)
product2 = Product("T-Shirt", 600)
product3 = Product("Shoes", 1000)

