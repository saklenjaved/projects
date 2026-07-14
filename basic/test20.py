score_card = {
    'virat': 55,
    'Dhoni': 30,
    'Sachin': 90,
    'Rohit': 70,
}

highest_score = 0
highest_scorrer = ""

for key, value in score_card.items():
    if value >= highest_score:
        highest_score = value
        highest_scorrer = key
print(highest_scorrer, highest_score)




