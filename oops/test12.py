class BatsMen():
    def __init__(self, name, runs, batting_style):
        self.name = name
        self.runs = runs
        self.batting_style = batting_style
        

class Bowler():
    def __init__(self, name, runs, bowling_style):
        self.name = name
        self.runs = runs
        self.bowling_style = bowling_style
        

##########################

class Player:
    def __init__(self, name, runs):
        self.name = name
        self.runs = runs
        
        
class Batsman(Player):
    def __init__(self, name, runs, batting_style):
        super().__init__(name, runs)
        self.batting_style = batting_style
        

player1 = Batsman("Virat", 50, "fast")