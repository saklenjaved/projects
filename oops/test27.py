import json

response = {
    "status": "success",
    "data": {
        "match_id": 101,
        "teams": ["India", "Australia"],
        "scorecard": [
            {"name": "Virat", "runs": 82, "out": False},
            {"name": "Gill", "runs": 0, "out": True}
        ]
    }
}


# # 1.Convert to JSON string and back

response_json = json.dumps(response)
print(response_json)


# # 2.Extract the match_id

print("Match Id:", response['data']['match_id'])


# # 3.Print names of players who got out

for player in response['data']['scorecard']:
    if player["out"] == False:
        print("Out Player:", player['name'])


# # 4.Calculate total runs from the scorecard

total_runs = 0
for player in response['data']['scorecard']:
    total_runs += player['runs']
print("Total Runs:", total_runs)
