f = open('input.txt')
grid = [list(line.strip()) for line in f]
m = len(grid)
n = len(grid[0])

changed = True
while changed:
    changed = False

    for i in range(m):
        for j in range(n):
            if grid[i][j] != '.':
                continue
            must_go_u = i > 0 and grid[i-1][j] in "|F7"
            must_go_d = i < m-1 and grid[i+1][j] in "|LJ"
            must_go_l = j > 0 and grid[i][j-1] in "-FL"
            must_go_r = j < n-1 and grid[i][j+1] in "-J7"

            cant_go_u = i == 0 or (i > 0 and grid[i-1][j] in "#-LJ")
            cant_go_d = i == m-1 or (i < m-1 and grid[i+1][j] in "#-F7")
            cant_go_l = j == 0 or (j > 0 and grid[i][j-1] in "#|J7")
            cant_go_r = j == n-1 or (j < n-1 and grid[i][j+1] in "#|FL")

            if cant_go_u and cant_go_d:
                must_go_l = must_go_r = True
            if cant_go_l and cant_go_r:
                must_go_u = must_go_d = True
            if cant_go_u and cant_go_l:
                must_go_d = must_go_r = True
            if cant_go_u and cant_go_r:
                must_go_d = must_go_l = True
            if cant_go_d and cant_go_l:
                must_go_u = must_go_r = True
            if cant_go_d and cant_go_r:
                must_go_u = must_go_l = True

            if must_go_u and must_go_d:
                grid[i][j] = '|'
                changed = True
            elif must_go_l and must_go_r:
                grid[i][j] = '-'
                changed = True
            elif must_go_u and must_go_r:
                grid[i][j] = 'L'
                changed = True
            elif must_go_u and must_go_l:
                grid[i][j] = 'J'
                changed = True
            elif must_go_d and must_go_l:
                grid[i][j] = '7'
                changed = True
            elif must_go_d and must_go_r:
                grid[i][j] = 'F'
                changed = True

cost = { '.': 0, '#': 0, '|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13 }

total_cost = 0
for i in range(m):
    for j in range(n):
        total_cost += cost[grid[i][j]] * (1 + i + j * 1000)
    #     print(grid[i][j], end='')
    # print()

print(total_cost)