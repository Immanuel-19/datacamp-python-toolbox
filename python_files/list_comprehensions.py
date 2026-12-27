nums = [12, 8, 21, 3, 16]

new_nums = []

# a traditional "for loop"

for num in nums:
    new_nums.append(num + 1)

print(new_nums)

# using a list comprehension

new_nums = [num + 1 for num in nums]

print(new_nums)



values = []

for num1 in range(0, 2):
    for num2 in range(6, 8):
        values.append((num1, num2))

print(values)

# Using a list comprehension to get the same pairs of numbers

values2 = [(num1, num2) for num1 in range(0, 2) for num2 in range(6, 8)]

print(values2)