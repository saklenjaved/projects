scores = {"Virat": 82, "Rohit": 45, "Gill": 67}
lookup_names = ["Virat", "Hardik", "Rohit", "Bumrah"]

for name in lookup_names:
    try:
        print(f"{name}, {scores[name]}")
    except:
        print(name, 0)

