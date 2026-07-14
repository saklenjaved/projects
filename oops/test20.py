players = [
    {"name": "Virat", "runs": 82, "balls": 55},
    {"name": "Gill", "runs": 45, "balls": 0},
    {"name": "Rahul", "runs": 34, "balls": 40}
]


# for player in players:
#     run_rate = 0
#     try:
#         run_rate = round(player['runs'] / player['balls'], 2)
#     except:
#         run_rate = 0
#     print(f"player name - {player['name']}, run rate - {run_rate}")


for player in players:
    run_rate = 0
    try:
        run_rate = round(player['runs'] / player['balls'], 2)
    except:
        run_rate = 0