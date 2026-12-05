from collections import deque
import re

def act(num, button):
    new_val = "12345"
    if m := re.fullmatch(r"\[(\d)\]", button):
        val = m.group(1)
        new_val = str(num) + val
    elif m := re.fullmatch(r"\[\*(\d)\]", button):
        val = int(m.group(1))
        new_val = str(num * val)
    elif m := re.fullmatch(r"\[\/(\d)\]", button):
        val = int(m.group(1))
        new_val = str(num // val)
    elif m := re.fullmatch(r"\[(\d)\->(\d)\]", button):
        val1 = m.group(1)
        val2 = m.group(2)
        new_val = str(num).replace(val1, val2)
    elif re.fullmatch(r"\[oct\]", button):
        new_val = oct(num)[2:]
    elif re.fullmatch(r"\[bksp\]", button):
        if len(str(num)) == 1:
            new_val = "0"
        else:
            new_val = str(num)[:-1]

    if len(new_val) > 4:
        return num
    # print(num, button, new_val)
    return int(new_val)


f = open('input.txt')
line = f.readline().strip()
buttons = line.split()

Q = deque([0])
seen = {0}
while Q:
    num = Q.popleft()

    for i, button in enumerate(buttons):
        next_num = act(num, button)
        
        if next_num not in seen:
            seen.add(next_num)
            Q.append(next_num)

print(sum(seen))