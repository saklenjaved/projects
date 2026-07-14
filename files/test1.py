file = open("files/test1.txt", "r")
list = []
for line in file:
    print(line)
    list.append(line)
file.close()

