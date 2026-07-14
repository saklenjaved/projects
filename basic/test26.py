# balls = "123136"

# dict = {"name": "irfan", "score": 50}

# names = ["irfan", "saklen", "zishan"]

players = [
    {"name": "Dhoni", "team": "CSK", "score": 78},
    {"name": "Kohli", "team": "RCB", "score": 100},
    {"name": "Rohit", "team": "MI", "score": 55},
    {"name": "Siraj", "team": "RCB", "score": 45},
]

# print name of the players.

for player in players:
    print(player['name'])



# print only RCB teams players name and score.

for player in players:
    if player['team'] == "RCB":
        print("RCB player :", player['name'] , "score :", player['score'])



# print only RCB team players total score.        

total_score = 0
for player in players:
    if player['team'] == "RCB":
        total_score += player['score']
print("Total Score of RCB players : ", total_score)



# print all teams. not duplicate

all_teams = []
for player in players:
    if player['team'] not in all_teams:
        all_teams.append(player['team'])
    
print(all_teams)



