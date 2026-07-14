# Write a function that takes a dictionary of student marks and returns the name of the student with the highest marks.


stud_dict = {
    "saklen": 70,
    "sabir": 60,
    "karan": 60,
    "ayan": 75
}

def get_top_student(stud_dict):
    highets_marks = 0
    top_student = ""
    
    for name, marks in stud_dict.items():
        if marks > highets_marks:
            highets_marks = marks
            top_student = name
    print(top_student, highets_marks)

get_top_student(stud_dict)





