scores_file = open("files/scores.txt", "r")

dict = {}
for line in scores_file:
    list = line.split()
    print(list[0])



