thisset = {"apple", "banana", "cherry", "apple"}
print(thisset)


# Set Constructor

thisset = set(("apple", "banana", "cherry"))
print(thisset)


# Access Items

thisset = {"apple", "banana", "cherry"}

for x in thisset:
    print(x)
    
    
thisset = {"apple", "banana", "cherry"}

print("banana" in thisset)



thisset = {"apple", "banana", "cherry"}

print("banana" not in thisset)


# Add Items

thisset = {"apple", "banana", "cherry"}
thisset.add("orange")

print(thisset)


# Add Sets

thisset = {"apple", "banana", "cherry"}
tropical = {"pineapple", "mango", "papaya"}

thisset.update(tropical)

print(thisset)


# Add Any Iterable

thisset = {"apple", "banana", "cherry"}
mylist = ["kiwi", "orange"]

thisset.update(mylist)

print(thisset)


# Remove banana 

thisset = {"apple", "banana", "cherry"}
thisset.remove("banana")

print(thisset)

thisset = {"apple", "banana", "cherry"}
thisset.discard("banana")

print(thisset)



thisset = {"apple", "banana", "cherry"}
x = thisset.pop()

print(x)
print(thisset)



# Join Sets with union()

set1 = {"a", "b", "c"}
set2 = {1, 2, 3}

set3 = set1.union(set2)
print(set3)


set1 = {"a", "b", "c"}
set2 = {1, 2, 3}

set3 = set1 | set2
print(set3)


# Join Multiple Sets

set1 = {"a", "b", "c"}
set2 = {1, 2, 3}
set3 = {"John", "Elena"}
set4 = {"apple", "banana", "cherry"}

myset = set1.union(set2, set3, set4)
print(myset)

# Join a set and a tuple

x = {"a", "b", "c"}
y = (1, 2, 3)

z = x.union(y)
print(z)



# Intersection

# Join set1 and set2, but keep only the duplicates:

set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set3 = set1.intersection(set2)
print(set3)

set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set3 = set1 & set2
print(set3)


set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set1.intersection_update(set2)
print(set1)



# Symmetric Differences
# Keep the items that are not present in both sets:

set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set3 = set1.symmetric_difference(set2)
print(set3)



set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set3 = set1 ^ set2
print(set3)



# Frozenset

x = frozenset({"apple", "banana", "cherry"})
print(x)
print(type(x))


