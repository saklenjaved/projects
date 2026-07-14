def wicket_counter(team_score, wicket):
    wicket_count = 0
    for score in team_score:
        if score == wicket:
            wicket_count += 1
    print(wicket_count)

wicket = "W"
team_score = "12446243645W213234433W234466642W112WW1234321W"
wicket_counter(team_score, wicket)




