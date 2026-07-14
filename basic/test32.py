# append() 
# remove()
# pop()
# sort()
# len()
# sort(reverse)
# split()
# join()
# replace()
# index()


fruits = []

fruits.append("Apple")  
fruits.append("Pineapple")
fruits.append("Cherry")
fruits.append("Kiwi")
fruits.append("Guava")

fruits.remove("Apple")
fruits.pop()
fruits.sort(reverse=True)

print(len(fruits))
print(fruits)


name = "my name is saklen"
list = name.split()

print(len(list))

print(list)

sentence = "-".join(list)


print(sentence)

new_sentence = sentence.replace("saklen", "zishan")
print(new_sentence)


