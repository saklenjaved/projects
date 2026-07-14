with open("practice/file3.txt", "w") as file:
    file.write("800\n")
    file.write("2500\n")
    file.write("500\n")
    file.write("1000\n")
    file.write("1000\n")
    
print("Expense logged successfully.")

print("-" * 30)

with open("practice/file3.txt", "r") as file:
    total_expense = 0
    for line in file:
        total_expense += int(line)

print(f"Total Expense: {total_expense}")