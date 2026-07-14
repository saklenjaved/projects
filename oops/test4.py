class Player():
    def __init__(self, name, type):
        self.name = name
        self.type = type
        
    def __str__(self):
        return f"{self.name} ({self.type})"
    
virat = Player("Virat Kohli", "Batsmen")
siraj = Player("Mo. Siraj", "Baller")

    
class Team():
    def __init__(self, name):
        self.name = name
        self.player_list = []
                
    def __str__(self):
        # 1. Start with the team name
        result = f"Team: {self.name}\nPlayers:\n"
                    
        # 3. Loop through the players and append them to the string
        for player in self.player_list:
            result += f" - {player}\n"  # This automatically calls player.__str__()
            
        return result

# --- Testing the code ---
india = Team("India")
india.player_list.append(virat)
india.player_list.append(siraj)

print(india)






