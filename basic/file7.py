# Write a function that takes a list and returns a new list with only even numbers.


def get_even_numbers(nums_list):
    even_list = []
    
    for num in nums_list:
        if num % 2 == 0:
            even_list.append(num)
    return even_list

my_nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(get_even_numbers(my_nums))



