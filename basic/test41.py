

players = [
    {"name": "Rohit", "runs": 45, "balls": 38},
    {"name": "Virat", "runs": 82, "balls": 55},
    {"name": "Gill", "runs": 0, "balls": 4},
    {"name": "Rahul", "runs": 34, "balls": 40},
    {"name": "Hardik", "runs": 112, "balls": 63}
]


# get_top_scorer(players) - returns the name of the highest scorer



def get_top_scorer(players):
    top_score = 0
    top_scorer = ""
    for player in players:
        if player['runs'] > top_score:
            top_score = player['runs']
            top_scorer = player['name']
            
    print("Top Scorer :", top_scorer)
    return top_score
top_scorer = get_top_scorer(players)




# get_ducks(players) - returns a list of names who scored 0

def get_ducks(players):
    duck_balls = 0
    duck_scored_players = ""
    for player in players:
        if player['runs'] == 0:
            duck_balls += 1
            duck_scored_players = player['name']
            
    print("Duck Balls :", duck_balls, "of played by", duck_scored_players)
    return duck_balls
get_ducks(players)



# add_performance_label(players) - returns the same list with a new key label added to each player: Duck / Below 50 / Half Century / Century

def add_performance_label(players):
    for player in players:
        
        if player['runs'] > 100:
            player['performance'] = "Century"
        elif player['runs'] > 50:
            player['performance'] = "Half Century"
        elif player['runs'] < 50:
            player['performance'] = "Below 50"
        elif player['runs'] == 0:
            player['performance'] = "Duck"
            
        print(player)
    return players

add_performance_label(players)




# build_scorecard(players) - returns:


def build_scorecard(players):
    fifty_plus = 0
    top_score = 0
    total_runs = 0
    duck_balls = 0
    for player in players:
        total_runs += player['runs']
        if player['performance'] == "Half Century":
            fifty_plus += 1    
    print("Total runs :", total_runs)
    print("Fifty Plus", fifty_plus)
    
    return top_score, duck_balls

build_scorecard(players)
get_top_scorer(players)
get_ducks(players)




{
    "total_runs": 273,
    "top_scorer": "Hardik",
    "ducks": 1,
    "fifty_plus": 3
}