squad = "Rohit Virat Gill Rahul Hardik Jadeja Ashwin Bumrah Shami Siraj Kuldeep"


# Convert this into a list

list = squad.split()
print(list)


# How many players are in the squad?

print("Total Players :" ,len(list))


# Jadeja is injured. Remove him

list.remove("Jadeja")
print(list)


# Add "Pant" to the squad

list.append("Pant")
print(list)


# Sort the squad alphabetically

list.sort()
print(list)


# Convert the final squad back into a string with " | " between names

new_list = " | ".join(list)
print(new_list)