# balls = [1, 4, 0, 6, 'w', 2, 3]

# total = 0
# for ball in balls:
#     total += ball
# print(total)


# balls = [1, 4, 0, 6, 'w', 2, 3]

# total = 0
# for ball in balls:
#     try:
#         total += ball
#     except:
#         print("Skipping:", ball)
# print(total)


scores = [45, 82, "out", 34, "out", 67]

total_scores = 0
for score in scores:
    try:
        total_scores += score
    except:
        print("Skipping:", score)
print(total_scores)