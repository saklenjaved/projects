# Print every ball bowled in the match, one per line
# Print the total runs scored in each over
# What is the total runs scored in the entire match?
# How many dot balls were bowled in the entire match?
# How many boundaries (4s and 6s) were hit in the entire match?
# Which over had the highest runs? Print the over number and its runs
# Which over had the most dot balls?
# Print only the balls where runs scored were more than 3


match = [
    [1, 4, 0, 6, 2, 1],
    [0, 0, 1, 2, 4, 6],
    [1, 1, 1, 0, 4, 6]
]

# Print every ball bowled in the match, one per line

for over in match:
    for ball in over:
        print(ball)
        
    
# Print the total runs scored in each over

for over in match:
    over_runs = 0
    for ball in over:
        over_runs += ball

    print("Over Total Runs :" , over_runs)
    

# What is the total runs scored in the entire match?

total_runs = 0
for over in match:
    for ball in over:
        total_runs += ball
        
print("Total Match Runs :",total_runs)


# How many dot balls were bowled in the entire match?

dot_balls = 0
for over in match:
    for ball in over:
        if ball == dot_balls:
            dot_balls += 1

print("Dot Balls of Match :" ,dot_balls)


# How many boundaries (4s and 6s) were hit in the entire match?

boundary = 0
for over in match:  
    for ball in over:
        if ball == 4 or ball == 6:
            boundary += 1
            
print("Boundaries in Match :", boundary)


# Which over had the highest runs? Print the over number and its runs

over_number = 0
highest_runs = 0
for over in match:
    runs = 0
    for ball in over:
        runs += ball
    
    if runs > highest_runs:
        highest_runs = runs
        over_number = over

print("Over Numbber :", match.index(over_number))    
print("Highest Runs :", highest_runs)


# Which over had the most dot balls?

most_dot_balls = 0
for over in match:
    dot_ball = 0
    for ball in over:
        if ball == 0:
            dot_ball += 1
         
    if dot_ball > most_dot_balls:
        most_dot_balls = dot_ball
           
print("Most Dot Balls :", most_dot_balls, "in list" )


# Print only the balls where runs scored were more than 3


for over in match:
    for ball in over:
        if ball > 3:
            print(ball)
        
        
        
        
        
        
        



