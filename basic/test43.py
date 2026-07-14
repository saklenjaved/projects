
# Rohit 45
# Virat 82
# Gill 0
# Rahul 34
# Hardik 11

def read_and_report():
    file = open("basic/squad.txt", "r")
    players = {}
    
    for text in file:
 
        name, score = text.split()
        players[name] = int(score)
        
    file.close()
    
    total_runs = 0
    top_scorer = ""    
    top_score = 0
    ducks = 0
    for name, runs in players.items():
        total_runs += runs
        
        if runs > top_score:
            top_score = runs
            top_scorer = name
        
        if runs == 0:
           ducks += 1
            
    print("Total Runs :", total_runs)
    print("Top Scorer :", top_scorer)
    print("Ducks :", ducks)
    # print(players)
    
    return f"Total Runs: {total_runs}, Top Scorer:  {top_scorer}, Ducks: {ducks}, Players: {players}"
    
    
read_and_report()

file2 = open("basic/report.txt", "w")

file2.write(str(read_and_report()))
file2.close()

