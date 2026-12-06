f = open('input.txt')
lines = [line.strip() for line in f]

connections = {}
for line in lines:
    a, b_list = line.split('-')
    if a not in connections:
        connections[a] = []
    for b in b_list.split(','):
        connections[a].append(b)
        if b not in connections:
            connections[b] = []
        connections[b].append(a)

candidates = []
for a in connections.keys():
    if len(connections[a]) == 4:
        candidates.append(a)

while len(candidates) > 1:
    to_remove = []
    for c in candidates:
        for b in connections[c]:
            if b not in candidates:
                to_remove.append(c)
                break
    for a in to_remove:
        candidates.remove(a)

print(candidates)