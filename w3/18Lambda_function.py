# lambda functions

# Syntax
# lambda arguments : expression
# map(), filter(), sorted()


x = lambda a: a + 10
print(x(5))



def myfunc(n):
  return lambda a : a * n
mydoubler = myfunc(2)

print(mydoubler(11))


# Lambda with Built-in Functions

# map()

numbers = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, numbers))
print(doubled)


# filter()

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))
print(odd_numbers)


# sorted()


scores = [("Alice", 50), ("Bob", 99), ("Charlie", 12)]
# 'x' represents each tuple. 'x[1]' extracts the second item (the numerical score).
# Python will sort the players from lowest score to highest score.
ranked_players = sorted(scores, key=lambda x: x[0])

print(ranked_players)


words = ["apple", "pie", "banana", "cherry"]
sorted_words = sorted(words, key=lambda x: len(x))
print(sorted_words)

