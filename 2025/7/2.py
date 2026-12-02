from functools import lru_cache

grid = []
x0 = 0
y0 = 0

@lru_cache(None)
def count_paths(y, x):
    if x < 0 or x >= len(grid[0]):
        return 0
    if y >= len(grid):
        return 1
    
    if grid[y][x] == '.':
        return count_paths(y+1, x)
    elif grid[y][x] == '^':
        return count_paths(y+1, x-1) + count_paths(y+1, x+1)
    return 0


f = open('input.txt', 'r')
lines = f.readlines()

grid = [ list(line.strip()) for line in lines]

for line in lines:
    if 'S' in line:
        start = (lines.index(line), line.index('S'))

(y0, x0) = start
grid[y0][x0] = '.'

paths = count_paths(y0, x0)
print(paths)
f.close()