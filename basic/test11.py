def balls_counter(team_score):
    balls_count = 0
    for ball in team_score:
        balls_count += 1
    print("Total Balls :", balls_count)
    print(balls_count / 6)

team_score = "12446243645W213234433W234466642W112WW1234321W"
balls_counter(team_score)

