def boundry_counter(team_score):
    boundry_count = 0
    for balls in team_score:
        if balls == boundry:
            boundry_count += 1
    print("Total Boundaries :", boundry_count)

boundry = "4"
team_score = "12446243645W213234433W234466642W112WW1234321W"
boundry_counter(team_score)






