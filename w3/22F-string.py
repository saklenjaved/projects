txt = f"The price is 49 dollars."
print(txt)


# Placeholders and Modifiers
price = 59
txt = f"The price in {price:.2f} dollars."
print(txt)


txt = f"The price is {20 * 59} dollars."
print(txt)  



price = 59
tax = 0.25
txt = f"The price is {price + (price * tax)}"
print(txt)



# You can perform if...else statements inside the placeholders:

price = 49
txt = f"It is very {'expensive' if price>50 else 'Cheap'}"
print(txt)


fruit = "apples"
txt = f"I Love {fruit.upper()}"
print(txt)



def myconverter(x):
    return x * 0.3048

txt = f"The plane is flying at a {myconverter(30000)} meter altitude"
print(txt)






# String format()

price = 49
txt = "The price is {} dollars"
print(txt.format(price))



quantity = 3
itemno = 567
price = 49

myorder = "I want {} pieces of item number {} for {:.2f} dollars."
print(myorder.format(quantity, itemno, price))


