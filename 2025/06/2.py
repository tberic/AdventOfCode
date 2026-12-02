f = open('input.txt', 'r')
lines = f.readlines()

ops = lines[-1]
positions = [x for x in range(len(ops)) if ops[x] in '+*']
positions.append(len(lines[0]))

# numbers = [ [lines[row][positions[x]:positions[x+1] - 1] for x in range(len(positions) - 1) ] for row in range(len(lines) - 1)]
# print(numbers)

total = 0
for x in range(len(positions) - 1):
    op = ops[positions[x]]

    numbers = [ int("".join([lines[row][pos] for row in range(len(lines) - 1)])) for pos in range(positions[x], positions[x+1] - 1) ]
    # print(op, numbers)

    if op == '+':
        res = 0
        for num in numbers:
            res += num
    elif op == '*':
        res = 1
        for num in numbers:
            res *= num

    # print(res)
    total += res

print(total)
f.close()