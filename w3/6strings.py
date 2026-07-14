# Multiline String

a = ''' Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua '''

print(a)




a = "Hello, World!"
print(a[1])


# Looping through a String

for x in "banana":
    print(x)
    

# String length

a = "Hello, World!"
print(len(a))



# Check String

txt = "The best things in life are free!"
print("free" in txt)


txt = "The best things in life are free!"
if "free" in txt:
    print("Yes, 'free' is present.")
    
    
# Check If not

txt = "The best things in life are free!"
print("expensive" not in txt)



txt = "The best things in life are free!"
if "expensive" not in txt:
    print("No, 'expensive' is NOT present.")
    
    
    
# Slicing Strings

b = "Hello World!"
print(b[2:])

# negative indexing

b = "Hello World!"
print(b[-5 :-1])


# Modifying String

a = "Hello, World!"
print(a.upper())
print(a.lower())
print(a.strip())
print(a.replace("H", "J"))
print(a.split(","))



# String Concatenation

a = "Hello"
b = "World"
c = a + b
print(c)

a = "Hello"
b = "World"
c = a + " " + b
print(c)




# Format Strings 

# F-strings
age = 36
txt = f"My name is John, I am {age}"
print(txt)

price = 59
txt = f"The price is {price:.2f} dollars"
print(txt)

txt = f"The price is {20 * 59} dollars"
print(txt)


txt = "We are the so-called \"Vikings\" from the north."
print(txt)


