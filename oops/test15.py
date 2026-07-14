class Player():
    def __init__(self, name, runs):
        self.name = name
        self.runs = runs
    
    def describe(self):
        return f"{self.name} scored {self.runs} runs."


class Batsman(Player):
    def __init__(self, name, runs, batting_style):
        super().__init__(name, runs)
        self.batting_style = batting_style
        
    def describe(self):
        return f"{super().describe()} | Batting Style: {self.batting_style}"

batsmen1 = Batsman("Virat", 120, "Fast")
print(batsmen1.describe())



class Bowler(Player):
    def __init__(self, name, wickets):
        super().__init__(name, 0)
        self.wickets = wickets

    def describe(self):
        return f"{self.name} took {self.wickets} wickets."
    
bowler1 = Bowler("Siraj", 12)
print(bowler1.describe())


class All_Rounder(Player):
    def __init__(self, name, runs, batting_style, wickets):
        super().__init__(name, runs)
        self.batting_style = batting_style
        self.wickets = wickets 
        
    def describe(self):
        return f"{super().describe()} | Batting Style: {self.batting_style} | Wickets: {self.wickets}"


player3 = All_Rounder("Dhoni", 100,"Fast", 5)
print(player3.describe())



