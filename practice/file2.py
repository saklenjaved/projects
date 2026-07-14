names_list = ["Saklen", "Zishan", "Rahul", "Amit"]

with open("practice/file2.txt", "w") as file:
    for name in names_list:
        file.write(name + "\n")
print("Names Saved in students.txt")    
    
print("-" * 30)

with open("practice/file2.txt", "r") as file:
    print("--Strudents List--")
    counter = 1
    for line in file:
        name = line.strip()
        print(f"{counter}. {name}")
        counter += 1