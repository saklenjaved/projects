# Creating ranges
# The range() function can be called with 1, 2, or 3 arguments, using this syntax:

# range(start, stop, step)



# Call range() With One Argument
x = range(10)
print(list(x))


# Call range() With Two Arguments
x = range(3, 10)
print(list(x))


# Call range() With Three Arguments
x = range(3, 10, 2)
print(list(x))


print(list(range(5)))
print(list(range(1, 6)))
print(list(range(5, 20, 3)))



for i in range(10):
    print(i)
    
    

# Slicing Ranges
r = range(10)
print(r[2])
print(r[:3])


r = range(0, 10, 2)
print(6 in r)
print(7 in r)


r = range(0, 10, 2)
print(len(r))

