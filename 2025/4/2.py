def count_adjacent(grid, i, j):
    directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    count = 0
    for di, dj in directions:
        if grid[i + di][j + dj] == '@':
            count += 1
    return count


f = open('input.txt', 'r')
lines = f.readlines()
grid = [list('.'+line.strip()+'.') for line in lines]
grid.append(list('.' * len(grid[0])))
grid = [list('.' * len(grid[0]))] + grid

remove = [[0 for j in range(len(grid[0]))] for i in range(len(grid))]

total = 0
while True:
    total_new = 0
    for i in range(1, len(grid)-1):
        for j in range(1, len(grid[0])-1):
            if grid[i][j] == '@':
                if count_adjacent(grid, i, j) < 4:
                    remove[i][j] = 1
                    total_new += 1
    if total_new == 0:
        break
    total += total_new

    for i in range(1, len(grid)-1):
        for j in range(1, len(grid[0])-1):
            if remove[i][j] == 1:
                grid[i][j] = '.'
                remove[i][j] = 0

print(total)
f.close()