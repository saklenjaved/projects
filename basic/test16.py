def balls_counter(virat_kohli):
    balls_count = 0
    for balls in virat_kohli:
        balls_count += 1
    print(balls_count)
    
virat_kohli = "442210433422231W"    
balls_counter(virat_kohli)


def runs_counter(virat_kohli):
    runs_count = 0
    for balls in virat_kohli:
        if balls.isdigit():
            runs_count += int(balls)
    print(runs_count)
     
virat_kohli = "442210433422231W"
runs_counter(virat_kohli)



