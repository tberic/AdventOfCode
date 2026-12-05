from collections import deque
import re

def act(num, button):
    if m := re.fullmatch(r"\[(\d)\]", button):
        val = m.group(1)
        return int(str(num) + val)
    elif m := re.fullmatch(r"\[\*(\d)\]", button):
        val = int(m.group(1))
        return num * val
    elif m := re.fullmatch(r"\[\/(\d)\]", button):
        val = int(m.group(1))
        return num // val
    elif m := re.fullmatch(r"\[(\d)\->(\d)\]", button):
        val1 = m.group(1)
        val2 = m.group(2)
        return int(str(num).replace(val1, val2))
    elif re.fullmatch(r"\[oct\]", button):
        return int(oct(num)[2:])
    elif re.fullmatch(r"\[bksp\]", button):
        if len(str(num)) == 1:
            return 0
        return int(str(num)[:-1])
    else:
        return num


f = open('input.txt')
line = f.readline().strip()
buttons = line.split()

initial = (0, (0,) * len(buttons))
Q = deque([initial])
possible = set()
seen = {initial}
while Q:
    num, pressed = Q.popleft()
    possible.add(num)

    for i, button in enumerate(buttons):
        if sum(pressed) < 3:
            next_pressed = list(pressed)
            next_pressed[i] += 1
            next_num = act(num, button)
            state = (next_num, tuple(next_pressed))
            
            if state not in seen:
                seen.add(state)
                Q.append(state)

print(sum(possible))