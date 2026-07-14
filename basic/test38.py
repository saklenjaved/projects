innings = "142060w314w206w1"

# How many runs were scored?

total_runs = 0
for run in innings:
    if run != "w":
        total_runs += int(run)
        
print("Total Runs :", total_runs)


# How many wickets fell?

total_wickets = 0
for ball in innings:
    if ball == "w":
        total_wickets += 1
        
print("Total Wickets :", total_wickets)


# How many dot balls were bowled?

dot_balls = 0
for ball in innings:
    if ball == "0":
        dot_balls += 1
        
print("Dot Balls :", dot_balls)


# How many boundaries (4s and 6s) were hit?

total_boundaries = 0
for ball in innings:
    if ball == "4" or ball == "6":
        total_boundaries += 1
        
print("Total Boundaries :", total_boundaries)


# How many balls were bowled excluding wickets?

total_balls = 0
for ball in innings:
    if ball == "w":
        continue
    total_balls += 1

print("Total Balls :", total_balls)