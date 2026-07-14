# file = open("files/test2.txt", "w")

# file.write("Sachin\n")

# file.close()


file = open("files/test2.txt", "w")

list = []
list.append("Rohit")
list.append("Siraj")
list.append("Virat")

file.write(str(list))

file.close()
print(list)