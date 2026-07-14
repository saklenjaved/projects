data = [
    {"name": "Virat", "runs": 82, "balls": 55},
    {"name": "Gill", "runs": 45, "balls": 0},
    {"name": "Rahul", "balls": 40},
    {"name": "Hardik", "runs": "not_out", "balls": 30}
]


for player in data:
    # strike_rate = 0
    try:
        strike_rate = round(player['runs'] / player['balls'], 2)
    except:
        strike_rate = "not_out"
        
    print(f"Player name: {player['name']}, Run rate: {strike_rate}")