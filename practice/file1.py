with open("practice/file1.txt") as file:
    read_file = file.read()
    
with open("practice/file2.txt", "w") as file2:
    file2.write(read_file)