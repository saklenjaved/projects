team = "Rohit Virat Gill Rahul Hardik Jadeja Ashwin Bumrah Shami Siraj Kuldeep"


# Convert the string into a list of players

list = team.split()
print(list)


# How many players are in the squad?

print(len(list))


# Jadeja is injured. Remove him from the squad

list.remove("Jadeja")
print(list)


# A new player "Pant" is added. Add him to the squad
# Print the updated squad size

list.append("Pant")
print(list)


# The last player added is also ruled out. Remove him without knowing his name (introduce .pop() here, one hint: there is a method that removes the last item)

list.pop()
print(list)


# Sort the remaining squad alphabetically

list.sort()
print(list)


# Convert the final squad back into a single string with " | " between names. Print it.

updated_list = " | ".join(list)
print(updated_list)
