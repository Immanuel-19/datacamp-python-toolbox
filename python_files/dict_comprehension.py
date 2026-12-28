pos_neg = {num: -num for num in range(9)}
print(pos_neg)


fellowship = ['frodo', 'samwise', 'merry', 'aragorn', 'legolas', 'boromir', 'gimli']

new_fellowship = {member:len(member) for member in fellowship}

print(new_fellowship)