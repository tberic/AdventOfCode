import heapq

def dijkstra(start, grid):
    Q = [(0, start)]
    visited = [[0 for j in range(len(grid[i]))] for i in range(len(grid))]
    while Q:        
        steps, (x, y) = heapq.heappop(Q)
        visited[x][y] = 1
        if grid[x][y] == 'S':
            return steps

        if x > 0 and grid[x - 1][y] != '#' and not visited[x - 1][y]:
            heapq.heappush(Q, (steps + 1, (x - 1, y)))
        if x < len(grid) and grid[x + 1][y] != '#' and not visited[x + 1][y]:
            heapq.heappush(Q, (steps + 1, (x + 1, y)))
        if y > 0 and grid[x][y - 1] != '#' and not visited[x][y - 1]:
            heapq.heappush(Q, (steps + 1, (x, y - 1)))
        if y < len(grid[0]) and grid[x][y + 1] != '#' and not visited[x][y + 1]:
            heapq.heappush(Q, (steps + 1, (x, y + 1)))

    return 0

def find_robots(grid):
    pos = []
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == '@':
                pos.append((i,j))
    return pos

def sum_distances(grid):    
    sum = 0
    pos = find_robots(grid)    
    for p in pos:
        sum += dijkstra(p, grid)
    return sum

f = open('input.txt')
grid = []

sol = 1
for line in f:
    if line.strip() == "":
        s = sum_distances(grid)
        sol *= s
        grid = []
    else:
        grid.append(line.strip())

print(sol)