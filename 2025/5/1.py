def id_in_range(id, ranges):
    for r in ranges:
        if r[0] <= id <= r[1]:
            return True
    return False


f = open('input.txt', 'r')
lines = f.readlines()

ranges = [list(map(int, line.strip().split('-'))) for line in lines if '-' in line]
ids = [int(line.strip()) for line in lines if line.strip().isdigit()]

total = 0
for id in ids:
    if id_in_range(id, ranges):
        total += 1

print(total)
f.close()