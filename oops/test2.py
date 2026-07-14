class Player():
    def __init__(self, name, balls, score, team, country):
        self.name = name
        self.balls = balls
        self.score = score
        self.team = team
        self.country = country
        
    def strike_rate(self):
        self.strike_rate = round((self.score/ self.balls)*100, 2)
        return " the strike rate of " + self.name + " is " + str(self.strike_rate)
    
    
virat = Player("Virat Kohli", 30, 85, "RCB", "India")
rohit = Player("Rohit Sharma", 43, 118, "MI", "India")
dhoni = Player("M S Dhoni", 50, 158, "CSK", "India")
rahul = Player("K L Rahul", 60, 103, "DC", "India")
sachin = Player("Sachin Tendulkar", 65, 156, "MI", "India")
gill = Player("Shubhman Gill", 63, 126, "RCB", "India")
raina = Player("Suresh Raina", 53, 100, "CSK", "India")
surya = Player("Surya Kumar Yadav", 55, 117, "MI", "India")
rashid = Player("Rashid Khan", 32, 79, "GT", "Afghanistan")
sanju = Player("Sanju Samson", 40, 108, "RR", "India")

# print(virat.name, virat.balls, virat.score, virat.team, virat.country)
# print(rohit.name, rohit.balls, rohit.score, rohit.team, rohit.country)
# print(dhoni.name, dhoni.balls, dhoni.score, dhoni.team, dhoni.country)
# print(rahul.name, rahul.balls, rahul.score, rahul.team, rahul.country)
# print(sachin.name, sachin.balls, sachin.score, sachin.team, sachin.country)
# print(gill.name, gill.balls, gill.score, gill.team, gill.country)
# print(raina.name, raina.balls, raina.score, raina.team, raina.country)
# print(surya.name, surya.balls, surya.score, surya.team, surya.country)
# print(rashid.name, rashid.balls, rashid.score, rashid.team, rashid.country)
# print(sanju.name, sanju.balls, sanju.score, sanju.team, sanju.country)


print(virat.strike_rate())
print(sanju.strike_rate())



