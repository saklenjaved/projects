import json

match = {
    "team": "India",
    "players": [
        {"name": "Virat", "runs": 82},
        {"name": "Rohit", "runs": 45}
    ]
}


# 1.Convert match to a JSON string using json.dumps()

match_json = json.dumps(match)
print(match_json)


# 2.Print it with indent=4 so he sees formatted output

match_json = json.dumps(match, indent=4)
print(match_json)


# 3.Convert it back to a dict using json.loads()

player = json.loads(match_json)
print(player)


# 4.Print the second player’s runs from the reconstructed dict


print(match['players'][1]['runs'])
    