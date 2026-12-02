def shape_area(shape):
    area = 0
    for row in shape:
        for cell in row:
            if cell == '#':
                area += 1
    return area


f = open('input.txt', 'r')
lines = f.readlines()

shapes = []
regions = []

i = 0
id = 0
while i < len(lines):
    line = lines[i].strip()
    if line == '':
        pass
    elif 'x' in line: #regions
        break
    elif ':' in line:
        id = int(line[:-1])
    else:
        shape = []
        while '#' in line or '.' in line:
            shape.append(list(line))
            i += 1
            line = lines[i].strip()
            if i >= len(lines):
                break
        shapes.append({'id': id, 'shape': shape, 'area': shape_area(shape)})
    i += 1

while i < len(lines):
    line = lines[i].strip()
    size, presents = line.split(': ')
    width, height = map(int, size.split('x'))
    presents = list(map(int, presents.split(' ')))
    regions.append({'width': width, 'height': height, 'presents': presents})
    i += 1

unsolvable = 0
trivial = 0
for region in regions:
    print(region)
    present_area = 0
    for i, n_presents in enumerate(region['presents']):
        present_area += shapes[i]['area'] * n_presents        

    area_available = region['width'] * region['height'] - present_area
    if area_available < 0:
        unsolvable += 1
        continue

    total_presents = sum(region['presents'])
    width_cells = region['width'] // 3
    height_cells = region['height'] // 3
    if width_cells * height_cells >= total_presents:
        trivial += 1
    
print(f"Unsolvable regions: {unsolvable}, Trivially solvable regions: {trivial}, Total regions: {len(regions)}")
f.close() 