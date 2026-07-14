def boundry_counter(team_score):
    boundry_count = 0
    for ball in team_score:
        if boundry == ball:
            boundry_count += 1
    print(boundry_count)

boundry = "6"
team_score = "1244624364665W213234433W234466642W112WW1234321W"
boundry_counter(team_score)




