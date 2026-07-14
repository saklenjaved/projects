import json

match = {
    "team": "India",
    "players": [
        {"name": "Virat", "runs": 82},
        {"name": "Rohit", "runs": 45}
    ]
}


def write_to_json():
    match_json = json.dumps(match)
    print(match_json)
    
    write_file = open("oops\match.json", "w")
    write_file.write(match_json)
    
    write_file.close()
    
    
write_to_json()


def read_to_json():
    
    read_file = open("oops\match.json", "r")
    new_file = read_file.read()
    
    match_file = json.loads(new_file)
    print(match_file)
    
    print(match_file['team'])
    
    read_file.close()

read_to_json()