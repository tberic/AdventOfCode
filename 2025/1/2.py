f = open('input.txt', 'r')
lines = f.readlines()

state = 50
password = 0
for line in lines:
    dir = line[0]
    val = int(line[1:])
    password += val // 100  # Count full cycles
    val = val % 100
    
    if dir == 'L':
        if state == 0:
            state -= val
            state += 100
        else:
            state -= val
            if state < 0:
                state += 100
                password += 1
            if state == 0:
                password += 1
    if dir == 'R':
        state += val
        if state >= 100:
            state -= 100
            password += 1


print(password)
f.close()