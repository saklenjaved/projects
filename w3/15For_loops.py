# Python For Loops

fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)
    
    
for x in "banana":
    print(x)
    

# break statement

fruits = ["apple", "banana", "cherry"]
for fruit in  fruits:
    if fruit == "banana":
        break
    print(fruit)
        
        
# continue Statement

fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    if fruit == "banana":
        continue
    print(fruit)


# Range() function

for x in range(6):
    print(x)
    

# Increment the sequence with 3 (default is 1):
for x in range(2, 30, 3):
    print(x)
    
    
# else
for x in range(6):
    print(x)
else:
    print("Finally Finished!")


# Nested Loops

adj = ["red", "big", "tasty"]
fruits = ["apple", "banana", "cherry"]

for x in adj:
    for y in fruits:
        print(x, y)
        
        