class Player():
    def __init__(self, name, type):
        self.name = name
        self.type = type
        
    def __str__(self):
        return f"{self.name} ({self.type})"
        
virat = Player("Virat Kohli", "Batsmen")
Siraj = Player("Mo. Siraj", "Baller")

# print(virat)
# print(Siraj)


class Team():
    def __init__(self, name):
        self.name = name
        self.players_team = []
        
    def __str__(self):
        result = f"Name: {self.name}\nPlayers: \n"
        for player in self.players_team:
            result += f" - {player}\n"
            
        return result
    
india = Team("India")
india.players_team.append(virat)
india.players_team.append(Siraj)

print(india)