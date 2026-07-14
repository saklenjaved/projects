match = [
    [1, 4, 0, 6, 2, 1],
    [0, 0, 1, 2, 4, 6],
    [1, 1, 1, 0, 4, 6]
]

# Print every ball bowled in the match

for over in match:
    for ball in over:
        print(ball)


# Total runs in the entire match
    
total_runs = 0
for over in match:
    for ball in over:
        total_runs += ball
    
print("Total Runs :", total_runs)


# Which over had the most runs?

most_runs = 0
over_number = 0
for over in match:
    runs = 0
    for ball in over:
        runs += ball
        
    if runs > most_runs:
        most_runs = runs
        over_number = over
        
print(most_runs, "most runs in over number ", match.index(over_number))


# How many dot balls in the entire match?

dot_balls = 0
for over in match:
    for ball in over:
        if ball == 0:
            dot_balls += 1

print(dot_balls, "Dot balls in entire match.")


# How many boundaries across all overs?

boundaries = 0
for over in match:
    for ball in over:
        if ball == 4 or ball == 6:
            boundaries += 1

print(boundaries, "Boundaries in entire match.")