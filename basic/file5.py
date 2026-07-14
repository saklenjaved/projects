# Create a dictionary for 3 students with their names as keys and marks as values. Print each student and their marks.

stud_dict = [{
    "name": "saklen",
    "marks": 80
},
{
    "name": "Karan",
    "marks": 70
},
{
    "name": "Sabir",
    "marks": 90
}]

for stud in stud_dict:
    print(f"{stud['name']} {stud['marks']} marks.")
    
    
stud_dict = {
    'saklen': 80,
    'karan': 70,
    'sabir': 60     
}

for name, age in stud_dict.items():
    print(f"name :{name}, age: {age}")