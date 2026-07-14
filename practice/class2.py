class BankAccount():
    def __init__(self, account_holder, account_number, balance, bank_name):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance
        self.bank_name = bank_name
        
    def account_details(self):
        return f"Account Holder: {self.account_holder}, Account Number: {self.account_number}, Bank: {self.bank_name}, Balance: {self.balance}"
    
    def deposit(self, amount):
        self.balance += amount
        return f"₹ {amount} deposited successfully."
    
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            return f"₹ {amount} withdrawn successfully."
        else:
            return f"Insufficient Balance."
        
    def check_balance(self):
        return f"Current Balance: ₹ {self.balance}"
    

account1 = BankAccount("Saklen Manek", 123456789, 25000, "Union Bank")
print(account1.account_details())
print(account1.deposit(10000))
print(account1.withdraw(5000))
print(account1.check_balance())
print("\n")

account2 = BankAccount("Zishan", 987654321, 50000, "Bank of Baroda")
print(account2.account_details())
print(account2.deposit(5000))
print(account2.withdraw(2000))
print(account2.check_balance())




class BankAccount():
    def __init__(self, account_holder, account_number, balance, bank_name):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance
        self.bank_name = bank_name
        
    def deposit(self, amount):
        self.balance += amount
        return f"{amount} deposited successfully."
    
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"{amount} withdrawl successfully.")
        else:
            print(f"Insufficient Balance.")
        
        
    def check_balance(self):
        return f"Current Balance: {self.balance}"
        
    def __str__(self):
        return f"Account Holder: {self.account_holder} | Account Number: {self.account_number} | Balance: {self.balance} | Bank: {self.bank_name}"
    

account1 = BankAccount("Saklen", 123456789, 5000, "Union Bank")
account2 = BankAccount("Zishan", 987654321, 15000, "Bank Of Baroda")

print(account1)
print(account1.deposit(2000))
print(account1.check_balance())
account1.withdraw(1000)
print(account1.check_balance())

print("\n")

print(account2)
print(account2.deposit(5000))
print(account2.check_balance())
account2.withdraw(2000)
print(account2.check_balance())