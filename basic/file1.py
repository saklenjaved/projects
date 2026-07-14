def hello_world(name, city):
    print("Hello ", name)
    print("you live in city: ", city)


# list = ["irfan", "saklen", "anees"]    
# my_city = "Ahemadabad"
# hello_world(list[2], my_city)

name_city_dict = {
    "name": "irfan",
    "city": "ahd"
}

name_city_list = [{
    "name": "irfan",
    "city": "ahd"
}, {
    "name": "saklen",
    "city": "jmn"
}]



hello_world(name_city_list[1]["name"], name_city_list[1]["city"])