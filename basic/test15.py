def balls_counter(rohit_sharma):
    balls_count = 0
    for balls in rohit_sharma:
        balls_count += 1
    print(balls_count)
    
rohit_sharma = "122432264W"    
balls_counter(rohit_sharma)


def runs_counter(rohit_sharma):
    runs_count = 0
    for balls in rohit_sharma:
        if balls.isdigit():
            runs_count += int(balls)
    print(runs_count)

rohit_sharma = "122432264W"
runs_counter(rohit_sharma)
