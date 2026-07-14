thistuple = ("apple", "banana", "cherry")
print(thistuple)


thistuple = ("apple", "banana", "cherry", "apple", "cherry")
print(thistuple)


thistuple = ("apple", "banana", "cherry")
print(len(thistuple))


# Create a Tuple with one item

tuple = ("apple",)
print(type(tuple))

tuple = ("apple")
print(type(tuple))


# The tuple() Constructor
# thistuple = tuple(("apple", "banana", "cherry"))
# print(thistuple)


# Access Tuple Items

thistuple = ("apple", "banana", "cherry")
print(thistuple[1])

thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
print(thistuple[2:5])


thistuple = ("apple", "banana", "cherry")
if "apple" in thistuple:
    print("Yes")
    

# Convert the tuple into a list, add "orange", and convert it back into a tuple
    
# thistuple = ("apple", "banana", "cherry")
# y = list(thistuple)
# y.append("orange")
# thistuple = tuple(y)
# print(y)


# remove items

# thistuple = ("apple", "banana", "cherry")
# y = list(thistuple)
# y.remove("apple")
# thistuple = tuple(y)
# print(y)


# thistuple = ("apple", "banana", "cherry")
# del thistuple
# print(thistuple)



# Unpacking a Tuple

fruits = ("apple", "banana", "cherry")
(green, yellow, red) = fruits

print(green)
print(yellow)
print(red)


fruits = ("apple", "banana", "cherry", "strawberry", "raspberry")
(green, yellow, *red) = fruits

print(green)
print(yellow)
print(red)



fruits = ("apple", "mango", "papaya", "pineapple", "cherry")
(green, *tropic, red) = fruits

print(green)
print(tropic)
print(red)


# Loop Tuples

thistuple = ("apple", "banana", "cherry")
for x in thistuple:
    print(x)
    
# While Loop

thistuple = ("apple", "banana", "cherry")
i = 0
while i > len(thistuple):
    print(thistuple[i])
    i = i + 1
    

# Join Tuples

tuple1 = ("a", "b", "c")
tuple2 = (1, 2, 3)

tuple3 = tuple1 + tuple2
print(tuple3)


fruits = ("apple", "banana", "cherry")
mytuple = fruits * 2
print(mytuple)


