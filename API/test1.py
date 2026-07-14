import requests


# def get_temperature(city):
#     url = "https://wttr.in/" + city + "?format=j1"
#     print(url)
#     response = requests.get(url)
#     data = response.json()
#     return data['current_condition'][0]['temp_C']

# today_temperature = get_temperature("Kolkata")
# print(today_temperature)


def get_weather_report(city):
    url = "https://wttr.in/" + city + "?format=j1"
    response = requests.get(url)
    data = response.json()
    
    dict = {}
    dict['temperature'] = data['current_condition'][0]['temp_C']
    dict['Country'] = data['nearest_area'][0]['country'][0]['value']
    dict['city'] = data['nearest_area'][0]['region'][0]['value']
    
    return dict

temperature = get_weather_report("Jamnagar")
print(temperature)


