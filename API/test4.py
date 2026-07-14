import json
import requests

def cricket_info():
    url1 = "https://api.cricapi.com/v1/series_info?apikey=eea78984-4f82-4998-9d83-8398c0f56953&id=baee917f-8dfe-4f69-ab81-5ea245cfe47c"
    
    response1 = requests.get(url1)
    data1 = response1.json()
    # print(data1)
    
    dict = {}
    dict['teams'] = data1['data']['matchList'][0]['teams']
    dict['teamInfo'] = data1['data']['matchList'][0]['teamInfo']
    dict['matchType'] = data1['data']['matchList'][0]['matchType']
    dict['status'] = data1['data']['matchList'][0]['status']
    
    print(dict)
    return dict

team_information = cricket_info()


with open("API/test4.txt", "w") as team_info:
    teamInfo = json.dumps(team_information, indent=4)
    team_info.write(str(teamInfo))
    



