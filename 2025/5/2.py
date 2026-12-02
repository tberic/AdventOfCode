f = open('input.txt', 'r')
lines = f.readlines()

ranges = [list(map(int, line.strip().split('-'))) for line in lines if '-' in line]
ranges.sort(key=lambda x: x[0])
# first we'll make all the ranges non-overlapping
i = 0
while i < len(ranges):
    j = i + 1
    while j < len(ranges):
        # check if ranges[i] overlaps with ranges[j]
        if not (ranges[i][1] < ranges[j][0] or ranges[j][1] < ranges[i][0]):
            # they overlap
            if ranges[i][0] <= ranges[j][0] and ranges[i][1] >= ranges[j][1]:
                # j is completely inside i
                del ranges[j]
                j -= 1
            else:
                # they partially overlap
                ranges[j][0] = ranges[i][1] + 1
        
        j += 1

    i += 1


total = 0
for r in ranges:
    total += r[1] - r[0] + 1

print(total)
f.close()