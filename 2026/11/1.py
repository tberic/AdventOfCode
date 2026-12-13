f = open('input.txt')
lines = [line.strip() for line in f]

acc = 2026
for line in lines:
    _, rhs = line.split(' = ')
    if 'if' in rhs:
        command, condition = rhs.split(' if ')
        _, op, val = condition.split(' ')
        val = int(val)
        if op == '<' and acc >= val:
            continue
        if op == '>' and acc <= val:
            continue
    else:
        command = rhs

    if '+' in command:
        _, val = command.split('acc + ')
        acc += int(val)
    else:
        val, _ = command.split(' - acc')
        acc = int(val) - acc


print(acc)