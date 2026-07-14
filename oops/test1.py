class Player():
    def __init__(self, name, balls, score):
        self.name = name
        self.balls = balls
        self.score = score

player1 = Player("Virat Kholi", 30, 85)


print(player1.name)
print(player1.balls)
print(player1.score)

dhoni = Player("MS Dhoni", 50, 100)
print(dhoni.name, dhoni.balls, dhoni.score)