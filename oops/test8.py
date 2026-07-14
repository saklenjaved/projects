class Person():
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    def __str__(self):
        return f"{self.name} is {self.age} years old."

person1 = Person("Saklen", 21)
person2 = Person("Faruk", 10)
person3 = Person("Irfan", 36)
person4 = Person("Javed", 42)
person5 = Person("Halima", 40)
# print(person1)
# print(person2)


class FriendGroup():
    def __init__(self, name):
        self.name = name
        self.members_list = []
    
    def add_member(self, person):
        self.members_list.append(person)
        print(f"The member {person.name} was added in {self.name}")

    def oldest_number(self):
        highest_age = 0
        for member in self.members_list:
            if member.age > highest_age:
                highest_age = member.age
        return f"Oldest Age: {highest_age}"
        
    
    def __str__(self):
        member_list_string = ""
        for member in self.members_list:
            member_list_string += member.name + " "
            
        return f"Group Name: {self.name}, Total Members: {len(self.members_list)}, Members names: {member_list_string}"
    
    
group1 = FriendGroup("Friend's Group")
group1.add_member(person1)
group1.add_member(person2)
group1.add_member(person3)
group1.add_member(person4)
group1.add_member(person5)
print(group1)
print(group1.oldest_number())




