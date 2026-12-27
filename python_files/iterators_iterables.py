word = 'Da'

it = iter(word)

print(next(it))
print(next(it))


word2 = 'Data'

it = iter(word2)

print(*it) # unpacking all elements of an iterable or iterator
print(*it)


dictionary = {'Immanuel': 'Chukwudubem', 'Gift': 'Chinwendu'}

for key, value in dictionary.items():
    print(key, value)


file = open('file.txt')
it = iter(file)

print(next(it))
print(next(it))


flash = ['jay garrick', 'barry allen', 'wally west', 'bart allen']

for person in flash:
    print(person)

superhero = iter(flash)

print(next(superhero))
print(next(superhero))
print(next(superhero))
print(next(superhero))


# passing an iterator object into list() and sum() functions

values = range(10, 21)

print(values)

values_list = list(values)

print(values_list)

values_sum = sum(values)

print(values_sum)