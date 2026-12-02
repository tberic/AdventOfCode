f = open('input.txt', 'r')
lines = f.readlines()

grid = [ list(line.strip()) for line in lines]

for line in lines:
    if 'S' in line:
        start = (lines.index(line), line.index('S'))

(y, x) = start
grid[y][x] = '.'
Q = []
Q.append( (y, x) )

num_of_splits = 0

while Q:
    y, x = Q.pop(0)
    if y >= len(grid) or x < 0 or x >= len(grid[0]) or grid[y][x] == '|':
        continue
    if grid[y][x] == '.':
        Q.append((y+1, x))
    elif grid[y][x] == '^':
        num_of_splits += 1
        Q.append((y-1, x-1))
        Q.append((y-1, x+1))

    grid[y][x] = '|'

print(num_of_splits)
f.close()