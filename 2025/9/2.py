import sys

def compress_coords(coords):
    coord_map = {}
    pos = 1
    for i in range(len(coords) - 1):
        coord_map[pos] = coords[i]
        if coords[i] + 1 == coords[i + 1]:
            pos += 1
        else:
            pos += 2
    coord_map[pos] = coords[-1]
    return coord_map

def get_compressed_coord(coord, coord_map):
    for k, v in coord_map.items():
        if v == coord:
            return k
    return None

sys.setrecursionlimit(10**6)
def flood_fill(grid, x, y, target_color):
    if x < 0 or x >= len(grid) or y < 0 or y >= len(grid[0]):
        return
    if grid[x][y] != BLACK:
        return
    grid[x][y] = target_color
    flood_fill(grid, x + 1, y, target_color)
    flood_fill(grid, x - 1, y, target_color)
    flood_fill(grid, x, y + 1, target_color)
    flood_fill(grid, x, y - 1, target_color)

def print_grid(grid):
    for y in range(len(grid[0])):
        for x in range(len(grid)):
            if grid[x][y] == BLACK:
                print('.', end='')
            elif grid[x][y] == RED:
                print('R', end='')
            elif grid[x][y] == GREEN:
                print('G', end='')
            elif grid[x][y] == OUTSIDE:
                print('O', end='')
        print()

def check_rectangle(grid, x1, y1, x2, y2):
    for i in range(min(x1, x2), max(x1, x2) + 1):
        for j in range(min(y1, y2), max(y1, y2) + 1):
            if grid[i][j] == OUTSIDE:
                return False
    return True


BLACK = 0
RED = 1
GREEN = 2
OUTSIDE = 3

f = open('input.txt', 'r')
lines = f.readlines()

points = [tuple(map(int, line.split(','))) for line in lines]

x_coords = list(set(point[0] for point in points))
y_coords = list(set(point[1] for point in points))
x_coords.sort()
y_coords.sort()

# coordinate compression
coord_map_x = compress_coords(x_coords)
coord_map_y = compress_coords(y_coords)
largest_x_pos = max(coord_map_x.keys()) + 2
largest_y_pos = max(coord_map_y.keys()) + 2

grid = [[BLACK for j in range(largest_y_pos)] for i in range(largest_x_pos)]

for point in points:
    compressed_x = get_compressed_coord(point[0], coord_map_x)
    compressed_y = get_compressed_coord(point[1], coord_map_y)
    grid[compressed_x][compressed_y] = RED
# print(grid)

for i in range(len(points)):
    if i == len(points) - 1:
        j = 0
    else:
        j = i + 1
    x1 = get_compressed_coord(points[i][0], coord_map_x)
    y1 = get_compressed_coord(points[i][1], coord_map_y)
    x2 = get_compressed_coord(points[j][0], coord_map_x)
    y2 = get_compressed_coord(points[j][1], coord_map_y)
    if x1 == x2:
        for y in range(min(y1, y2), max(y1, y2) + 1):
            if grid[x1][y] == BLACK:
                grid[x1][y] = GREEN
    elif y1 == y2:
        for x in range(min(x1, x2), max(x1, x2) + 1):
            if grid[x][y1] == BLACK:
                grid[x][y1] = GREEN
    else:
        raise ValueError("Non-axis-aligned line segment detected.")

# pick one starting point to flood fill
flood_fill(grid, 0, 0, OUTSIDE)
for x in range(largest_x_pos):
    for y in range(largest_y_pos):
        if grid[x][y] == BLACK:
            flood_fill(grid, x, y, GREEN)
# print_grid(grid)

max_area = 0
for i in range(len(points)):
    for j in range(i + 1, len(points)):
        p1 = points[i]
        p2 = points[j]
        x1 = get_compressed_coord(p1[0], coord_map_x)
        y1 = get_compressed_coord(p1[1], coord_map_y)
        x2 = get_compressed_coord(p2[0], coord_map_x)
        y2 = get_compressed_coord(p2[1], coord_map_y)
        
        if not check_rectangle(grid, x1, y1, x2, y2):
            continue

        area = (abs(p1[0] - p2[0]) + 1) * (abs(p1[1] - p2[1]) + 1)
        if area > max_area:
            max_area = area
            best_pair = (p1, p2)

print(max_area)
f.close()