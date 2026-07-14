balls = [1,4,0,6,2,1,0,3,"W",2,1,4]

def calculate_score(balls):
    total = 0
    for ball in balls:
        if ball == "W":
            break
        total += ball
    print(total)
    
calculate_score(balls)

def balls_counter(balls):
    for ball in balls:
        if ball != "W":
            print(ball) 
    
balls_counter(balls)


def ball_counter(balls):
    for ball in balls:
        if ball == 1 or ball == 2:
            print(ball)
    
ball_counter(balls)



