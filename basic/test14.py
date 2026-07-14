# def total_score(team_score):
#     total = 0
#     for num in team_score:
#         if num.isdigit():
#             total += int(num)
#     print(total)

# wicket = "W"
# team_score = "1244624364665W213234433W234466642W112WW1234321W"
# total_score(team_score)





def total_score():
    total_runs = 0
    for ball in team_score:
        if ball != "W":
            total_runs += int(ball)
    print(total_runs)

team_score = "12446243645W213234433W234466642W112WW1234321W"
total_score()




