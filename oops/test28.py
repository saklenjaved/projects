# def greet_player():
#     message = "Welcome " + player_name
#     return message

# print(greet_player())





# player = {"name": "Virat", "runs": 82}

# summary = "Player " + player["name"] + " scored " + player["runs"] + " runs"
# print(summary)




# player = {"name": "Virat", "runs": 82, "balls":}

# print(player["name"])
# print(player["runs"])
# print(player["balls"])




# top_scorers = ["Virat", "Rohit", "Gill", ]

# print(top_scorers[0])
# print(top_scorers[1])
# print(top_scorers[2])
# # print(top_scorers[3])




def get_player_summary(players, name):
    for player in players:
        if player["name"] == name:
            runs = player["runs"]
            balls = player["balls"]
            strike_rate = round(runs / balls * 100, 2)
            summary = name + " scored " + str(runs) + " runs at SR " + str(strike_rate)
            return summary

players = [
    {"name": "Virat", "runs": 82, "balls": 55},
    {"name": "Rohit", "runs": 45, "balls": 38}
]

print(get_player_summary(players, "Virat"))
print(get_player_summary(players, "Bumrah"))

