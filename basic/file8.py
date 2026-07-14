# Create a list of 10 numbers. Using a list comprehension, return a new list where each number is squared.

nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

result = []
for num in nums:
    result.append(num * num)
print("Squared Numbers : ", result)


nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

squared_nums = [num ** 2 for num in  nums]
print(squared_nums)
