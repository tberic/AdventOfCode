def count_adjacent(grid, i, j):
    directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    count = 0
    for di, dj in directions:
        if grid[i + di][j + dj] == '@':
            count += 1
    return count


f = open('input.txt', 'r')
lines = f.readlines()
grid = ['.'+line.strip()+'.' for line in lines]
grid.append('.' * len(grid[0]))
grid = ['.' * len(grid[0])] + grid
print(grid)

total = 0
for i in range(1, len(grid)-1):
    for j in range(1, len(grid[0])-1):
        if grid[i][j] == '@':
            if count_adjacent(grid, i, j) < 4:
                total += 1

print(total)
f.close()