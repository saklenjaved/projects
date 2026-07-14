import requests

def weather_comparison_tool(city1, city2):
    url1 = "https://wttr.in/"+ city1 +"?format=j1"
    response1 = requests.get(url1)
    data1 = response1.json()

    # print(data1['nearest_area'][0]['country'][0]['value'])

    url2 = "https://wttr.in/"+ city2 +"?format=j1"
    response2 = requests.get(url2)
    data2 = response2.json()
    
    dict = {}
    dict['temperature1'] = data1['current_condition'][0]['temp_C']
    dict['temperature2'] = data2['current_condition'][0]['temp_C']

    
    # print(data2)
    print(dict)
        
    if dict['temperature1'] > dict['temperature2']:
        print(f"{data1['nearest_area'][0]['region'][0]['value']} is Hotter than {data2['nearest_area'][0]['region'][0]['value']}")
    else:
        print(f"{data2['nearest_area'][0]['region'][0]['value']} is Hotter than {data1['nearest_area'][0]['region'][0]['value']}")
        

weather_comparison_tool("Jamnagar", "Mumbai")

