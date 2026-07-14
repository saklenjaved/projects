file1 = open("files/test1.txt", "r")
name = file1.read()
file1.close()


file2 = open("files/team.txt", "w")
file2.write(name)
file2.close()