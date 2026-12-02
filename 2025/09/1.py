f = open('input.txt', 'r')
lines = f.readlines()

points = [tuple(map(int, line.split(','))) for line in lines]

max_area = 0
for i in range(len(points)):
    for j in range(i + 1, len(points)):
        p1 = points[i]
        p2 = points[j]
        area = abs(p1[0] - p2[0] + 1) * abs(p1[1] - p2[1] + 1)
        if area > max_area:
            max_area = area
            best_pair = (p1, p2)

print(max_area)
f.close()