result = (num for num in range(6))

print(type(result))

for num in result:
    print(num)


# Generator functions

def num_sequence(n):

    i = 0

    while i < n:
        yield i 
        i += 1

result = num_sequence(5)

print(type(result))

for i in result:
    print(i)


# Create generator object: result
result = (num for num in range(31))

# Print the first 5 values
print(next(result))
print(next(result))
print(next(result))
print(next(result))
print(next(result))

# Print the rest of the values
for value in result:
    print(value)
