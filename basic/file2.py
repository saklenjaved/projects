# Write a function that takes a list of numbers and returns the sum without using the built-in sum().

def sum(nums):
    total = 0
    for num in nums:
        total += num
    return total
list = [1, 2, 3, 4, 5]
print(sum(list))






