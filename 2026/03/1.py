f = open("input.txt")
grid = [line.strip() for line in f]

m = len(grid)
n = len(grid[0])

sol = 0
for y in range(m - 1):
    for x in range(n - 1):
        for size in range(1, min(n - x, m - y)):
            if grid[y][x] == '#' and grid[y][x + size] == '#' and grid[y + size][x] == '#' and grid[y + size][x + size] == '#':
                sol += 1

print(sol)