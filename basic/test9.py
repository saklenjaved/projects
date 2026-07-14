def wicket_check(batsmen):
    # ball_counter = 0
    # boundry_counter = 0
    for ball in batsmen:
        # ball_counter += 1
        # boundry_counter += 1
        if ball == "4":
            print(ball)

 
batsmen1 = "12446243645"
wicket_check(batsmen1)

def boundry_check(batsmen, boundry):
    boundry_count = 0
    for ball in batsmen:
        if ball == boundry:
            boundry_count += 1
    print(boundry_count)

boundry = "6"
batsmen1 = "12446243645"
boundry_check(batsmen1, boundry)



def ball_counter(batsmen):
    ball_count = 0
    for ball in batsmen:
        ball_count += 1
    print(ball_count)

batsmen1 = "12446243645"
ball_counter(batsmen1)

