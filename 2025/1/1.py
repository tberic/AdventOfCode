f = open('input.txt', 'r')
lines = f.readlines()

state = 50
password = 0
for line in lines:
    dir = line[0]
    val = int(line[1:])
    
    if dir == 'L':
        state -= val
        while state < 0:
            state += 100
    if dir == 'R':
        state += val
        while state >= 100:
            state -= 100
    
    if state == 0:
        password += 1


print(password)
f.close()