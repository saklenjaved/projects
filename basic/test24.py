balls = "124166"

def total_balls(balls):
    total = 0
    for ball in balls:
        total += 1
    print(total)

total_balls(balls)


def total_score(balls):
    score_count = 0
    for ball in balls:
        score_count += int(ball)
    print(score_count)

total_score(balls)


def boundry_counter(balls):
    boundry_count = 0
    for ball in balls:
        if ball == "4":
            boundry_count += 1
    print(boundry_count)

boundry_counter(balls)


def sixer_counter(balls):
    sixer_count = 0
    for ball in balls:
        if ball == "6":
            sixer_count += 1
    print(sixer_count)

sixer_counter(balls)






