score_card = {
    'virat': 55,
    'Dhoni': 30,
    'Sachin': 90,
    'Rohit': 70
}

total = 0

for key, value in score_card.items():    
    total += value
print(total)



score_card = {
    'virat': 55,
    'Dhoni': 30,
    'Sachin': 90,
    'Rohit': 70
}

total = 0
for key, value in score_card.items():
    if value > 50:
        total += value
print(total)  