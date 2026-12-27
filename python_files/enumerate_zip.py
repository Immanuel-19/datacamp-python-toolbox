avengers = ['hawkeye', 'iron man', 'thor', 'quicksilver']

e = enumerate(avengers)

print(list(e))

for index, value in enumerate(avengers):
    print(index, value)



names = ['barton', 'stark', 'odinson', 'maximoff']

z = zip(avengers, names)

print(list(z))

for z1, z2 in zip(avengers, names):
    print(z1, z2)



mutants = ['charles xavier', 'bobby drake', 'kurt wagner', 'max eisenhardt', 'kitty pryde']
powers = ['telepathy', 'thermokinesis', 'teleportation', 'magnetokinesis', 'intagibility']

mutants_zip = zip(mutants, powers)

print(*mutants_zip)

mutants_zip = zip(mutants, powers)

result1, result2 = zip(*mutants_zip)

print(result1)
print(result2)