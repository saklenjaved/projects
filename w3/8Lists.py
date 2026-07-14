list = ["apple", "banana", "cherry"]
print(list)
print(len(list))


list1 = ["apple", "banana", "cherry"]
list2 = [1, 5, 7, 9, 3]
list3 = [True, False, False]
print(list1, list2, list3)

list = ["abc", 34, True, 40, "male"]
print(list)


# this_list = list(("apple", "banana", "cherry"))
# print(this_list)



# Access list items

this_list = ["apple", "banana", "cherry"]
print(this_list[-1])


thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(this_list[2:5])

thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(this_list[-4:-1])


this_list = ["apple", "banana", "cherry"]
if "apple" in this_list:
    print("Yes, 'apple' is in the fruits list.")
    
    

# Change list items

fruits = ["apple", "banana", "cherry"]
fruits[1] = "blackcurrant"
print(fruits)


thislist = ["apple", "banana", "cherry", "orange", "kiwi", "mango"]
thislist[1:3] = ["blackcurrant", "watermelon"]
print(thislist)



# Insert items

thislist = ["apple", "banana", "cherry"]
thislist.insert(2, "watermelon")
print(thislist)


# Add List Items

fruits_list = ["apple", "banana", "cherry"]
fruits_list.append("orange")
print(fruits_list)


# Extend List

fruits_list = ["apple", "banana", "cherry"]
tropical = ["mango", "pineapple", "papaya"]
fruits_list.extend(tropical)
print(fruits_list)

# Add any Iterable

fruits = ["apple", "banana", "cherry"]
tuple = ("kiwi", "orange")
fruits.extend(tuple)
print(fruits)


# Remove specified Items

fruits = ["apple", "banana", "cherry"]
fruits.remove("banana")
print(fruits)


fruits = ["apple", "banana", "cherry"]
fruits.pop(1)
print(fruits)


fruits = ["apple", "banana", "cherry"]
del fruits[0]
print(fruits)

fruits = ["apple", "banana", "cherry"]
del fruits 

fruits = ["apple", "banana", "cherry"]
fruits.clear()
print(fruits)



# Loop Through a List

fruits = ["apple", "banana", "cherry"]
for x in fruits:
    print(x)

fruits = ["apple", "banana", "cherry"]
for i in range(len(fruits)):
    print(fruits[i])
    
    
# Using a While Loop

fruits = ["apple", "banana", "cherry"]
i = 0 
while i < len(fruits):
    print(fruits[i])
    i = i + 1
    
    
# Looping Using List Comprehension
fruits = ["apple", "banana", "cherry"]
[print(x) for x in fruits]


# List Comprehension

fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
new_list = []

for x in fruits:
    if "a" in x:
        new_list.append(x)
        
print(new_list)


fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
new_list = [x for x in fruits if "a" in x]
print(new_list)



# Sort List Alphanumerically

fruits = ["orange", "mango", "kiwi", "pineapple", "banana"]
fruits.sort()
print(fruits)


# Sort the list numerically:

list = [100, 50, 65, 22, 23]
list.sort()
print(list)

# Sort Descending

fruits = ["orange", "mango", "kiwi", "pineapple", "banana"]
fruits.sort(reverse=True)
print(fruits)


# Customize Sort Function

def myFunc(n):
    return abs(n - 50)

list = [100, 50, 65, 82, 23]
list.sort(key=myFunc)
print(list)


# Reverse Order

fruits = ["banana", "Orange", "Kiwi", "cherry"]
fruits.reverse()
print(fruits)


# Join Lists

# join two Lists

list1 = ["a", "b", "c"]
list2 = [1, 2, 3]

list3 = list1 + list2
print(list3)

# append list2 in list1

list1 = ["a", "b", "c"]
list2 = [1, 2, 3]

for x in list2:
    list1.append(x)
    
print(list1)


list1 = ["a", "b", "c"]
list2 = [1, 2, 3]

list1.extend(list2)
print(list1)


