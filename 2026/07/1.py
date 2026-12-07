import re

Point = tuple[int, int]

def plus(A: Point, B: Point) -> Point:
    return (A[0] + B[0], A[1] + B[1])

def minus(A: Point, B: Point) -> Point:
    return (A[0] - B[0], A[1] - B[1])

def scale(factor: int, A: Point) -> Point:
    return (factor * A[0], factor * A[1])

def midpoint(A: Point, B: Point) -> Point:
    return ((A[0] + B[0]) // 2, (A[1] + B[1]) // 2)


f = open('input.txt')
lines = [line.strip() for line in f]

pos = {}
i = 0
while lines and ('SHOVEL' not in pos):
    if i >= len(lines):
        i = 0
    line = lines[i]
    if m := re.match(r"(.*) is at (\d*),(\d*)", line):
        name = m.group(1)
        x = int(m.group(2))
        y = int(m.group(3))
        pos[name] = (x, y)
        lines.pop(i)
    elif m := re.match(r"(.*) is (.*),(.*) from (.*)", line):
        name = m.group(1)
        x = int(m.group(2))
        y = int(m.group(3))
        other = m.group(4)
        if other in pos:
            lines.pop(i)
            pos[name] = plus(pos[other], (x, y))
        else:
            i += 1
    elif m := re.match(r"(.*) is between (.*) and (.*)", line):
        middle = m.group(1)
        A = m.group(2)
        B = m.group(3)

        if A in pos and B in pos:
            pos[middle] = midpoint(pos[A], pos[B])
            lines.pop(i)
        elif A in pos and middle in pos:
            pos[B] = plus(pos[A], scale(2, minus(pos[middle], pos[A])))
            lines.pop(i)
        elif B in pos and middle in pos:
            pos[A] = plus(pos[B], scale(2, minus(pos[middle], pos[B])))
            lines.pop(i)
        else:
            i += 1
    else:
        print(f'UNKONWN COMMAND {lines}')

print(pos)
print(pos['SHOVEL'])