f = open('input.txt', 'r')
lines = f.readlines()

numbers = [ list(map(int, line.strip().split()))  for line in lines[:-1] ]

pos = 0
total = 0
for op in lines[-1].strip().split():    
    if op == '+':
        res = 0
        for i in range(len(numbers)):
            res += numbers[i][pos]
    elif op == '*':
        res = 1
        for i in range(len(numbers)):
            res *= numbers[i][pos]

    pos += 1
    total += res

print(total)
f.close()