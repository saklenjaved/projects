class Player():
    def __init__(self, name, balls, score, team, country):
        self.name = name
        self.balls = balls
        self.score = score
        self.team = team
        self.country = country
        
    def strike_rate(self):
        self.strike_rate = round((self.balls / self.score) * 100 ,2)
        return str(self.strike_rate)
    
    def performance(self):
        self.performance = None
        if self.score >= 100:
            self.performance = "Century"
        elif self.score >= 50:
            self.performance = "Half Century"
        elif self.score <= 50:
            self.performance = "below 50"
        elif self.score == 0:
            self.performance = "Duck"
        
        return self.performance
    
    def __str__(self):
        self.strike_rate = self.strike_rate()
        self.performance = self.performance()
        output = self.name + " | " + self.team + " | " + self.country + " | " + self.strike_rate + " | " + self.performance
        return output
    
virat = Player("Virat Kohli", 45, 90, "RCB", "India")
rohit = Player("Rohit Sharma", 42, 120, "MI", "India")

print(virat)
print(rohit)



