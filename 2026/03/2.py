f = open("input.txt")
grid = [line.strip() for line in f]

m = len(grid)
n = len(grid[0])

trees = [
    (y, x)
    for y, row in enumerate(grid)
    for x, cell in enumerate(row)
    if cell == '#'
]

occupied = set(trees)

squares = 0
for i, (y1, x1) in enumerate(trees):
    for y2, x2 in trees[i + 1:]:
        dy, dx = y2 - y1, x2 - x1
        if (dy - dx) % 2:
            continue

        other = (
            ( (y1 + y2 - dx) // 2, (x1 + x2 + dy) // 2 ),
            ( (y1 + y2 + dx) // 2, (x1 + x2 - dy) // 2 )
        )

        if all(point in occupied for point in other):
            diagonal = ((y1, x1), (y2, x2))
            if diagonal < tuple(sorted(other)):
                squares += 1

print(squares)

# sol = set()
# for y in range(m):
#     for x in range(n):
#         for dy in range(m):
#             for dx in range(n):
#                 if dy == 0 and dx == 0:
#                     continue

#                 points = (
#                     (y, x),
#                     (y + dy, x + dx),
#                     (y + dx, x - dy),
#                     (y + dx + dy, x - dy + dx),
#                 )

#                 if all(0 <= py < m and 0 <= px < n for py, px in points):
#                     if all(grid[py][px] == '#' for py, px in points):
#                         sol.add(tuple(sorted(points)))

# print(len(sol))