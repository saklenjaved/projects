players = [
    {"name": "Rohit", "runs": 45, "balls": 38},
    {"name": "Virat", "runs": 82, "balls": 55},
    {"name": "Gill", "runs": 0, "balls": 4},
    {"name": "Rahul", "runs": 34, "balls": 40},
    {"name": "Hardik", "runs": 112, "balls": 63}
]

# Print each player's name and runs

for player in players:
    print(player['name'], player['runs'])


# Who got a duck?

for player in players:
    if player['runs'] == 0:
        print(player['name'], "get duck")


# Who scored the most runs?

highest_runs = 0
for player in players:
    if player['runs'] > highest_runs:
        highest_runs = player['runs']

print(player['name'],"scored", highest_runs, "most runs")


# Calculate and print strike rate for each player (runs/balls*100, round to 1 decimal)

run_rate = {}
for player in players:
    player['run_rate'] = round((player['runs']/ player['balls'] *  100), 1)
    
    print(player)


# How many players scored above 50?

most_scored_players = 0
for player in players:
    if player['runs'] > 50:
        most_scored_players += 1
        
    # print(player['name'], "scored more than 50")
print("Total ", most_scored_players, "players scored more than 50")
    