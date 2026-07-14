players = [
    {"name": "Virat", "runs": 82, "balls": 55},
    {"name": "Rohit", "runs": 99, "balls": 72},
    {"name": "Gill", "runs": 0, "balls": 4},
    {"name": "Rahul", "runs": 34, "balls": 40},
    {"name": "Hardik", "runs": 112, "balls": 63},
]

# Print players name and their runs

def player_performance(players):
    for player in players:
        print("Players Name : " , player['name'])
        print("Players Runs : " , player['runs'])
        
player_performance(players)


# check centuries 100 and above = century, 50 and above = Half century, below 50 = below 50

def century_check(players):
    for player in players:
        if player['runs'] > 100:
            print(player['name'], ": Century")
        elif player['runs'] > 50:
            print(player['name'], ": Half Century")
        else: 
            print(player['name'], ": below 50")
                 
century_check(players)



# Print only players name whose runs above 50 

def above_50(players):
    for player in players:
        if player['runs'] > 50:
            print(player['name'])
    
above_50(players)


# Add run rate in players dictionary and print

def add_run_rate(players):
    for player in players:
        print("Players Name :" , player['name'])
        print("Players Runs :" , player['runs'])
        print("Players Run rate" , player['runs'] / player['balls'])    
        player['runrate'] = (player['runs'] / player['balls'])
        
add_run_rate(players)
print(players)


