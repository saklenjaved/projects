match = [
    [1, 4, 0, 6, 2, 1],
    [0, 0, 3, 2, 5, 6],
    [1, 1, 3, 2, 4, 6]
]


# runs = [1, 1, 1, 0, 4, 6]

# total = 0
# for run in runs:
#     total += run
# print(total)


# Print runs scored in each over

for over in match:
    over_runs = 0
    for run in over:
        over_runs += run
    print("Overs Runs :", over_runs)
        

# Which over had the most runs?
        
highest_runs = 0
over_number = 0
for over in match:
    total_runs = 0
    for run in over:
        total_runs += run
        
    if total_runs > highest_runs:
        highest_runs = total_runs
        over_number = over

print("Most Runs :", highest_runs, "Over Number :", match.index(over_number))


# Total match runs

total_runs = 0
for over in match:
    for run in over:
        total_runs += run
print("Total Runs :", total_runs)
        




