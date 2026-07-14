balls = "124166"


def total_balls(balls):
    ball_count = 0
    for ball in balls:
        ball_count += 1
    print(ball_count)

total_balls(balls)


def total_score(balls):
    score_count = 0
    for ball in balls:
        score_count += int(ball)
    print(score_count)
    
total_score(balls)


def boundry_counter(balls):
    boundry_count = 0
    for ball in  balls:
        if ball == "4":
            boundry_count += 1
    print(boundry_count)
    
boundry_counter(balls)


def six_counter(balls):
    six_count = 0
    for ball in balls:
        if ball == "6":
            six_count += 1
    print(six_count)
    
six_counter(balls)
