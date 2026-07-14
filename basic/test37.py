match = [
    [1, 4, 0, 6, 2, 1],
    [0, 0, 1, 2, 4, 6],
    [1, 1, 1, 0, 4, "W"]
]


# 1. Print runs scored in each over


for over in match:
    over_runs = 0        
    for ball in over:
        if ball == "W":
            continue
        over_runs += ball
    
    print(over_runs)


# 2. Which over had the most runs?

most_runs = 0
over_number = 0
for over in match:
    runs = 0
    for ball in over:
        if ball == "W":
            continue
        runs += ball
        
    if runs > most_runs:
        most_runs = runs
        over_number = over
        
print(match.index(over_number), most_runs)


# 3. Total match runs


total_runs = 0
for over in match:
    for ball in over:
        if ball == "W":
            continue
        total_runs += ball
    
print(total_runs)



# 1. print numbers 1 to 10 using a for loop. use range()


for num in range(1, 11):
    print("Numbers :", num)


# 2. print only even over numbers from 1 to 20


for num in range(2, 21, 2):
        print("Even Numbers :", num)

# 3. Print a countdown from 10 to 1 


for num in range(10, -1, -1):
    print("Reverse Numbers :", num) 
    
    

for num in range(1, 6, 1):  
    print(num)
    
    
    
for i in range(1, 7):
    to_print = []
    for j in range(i):
        to_print.append(j)
    print(to_print)
    
