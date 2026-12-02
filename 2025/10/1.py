from copy import deepcopy
from queue import PriorityQueue

def flip(c):
    return '#' if c == '.' else '.'

def Dijkstra(diagram, buttons):
    PQ = PriorityQueue()    
    PQ.put( (0, '.' * len(diagram)) )

    visited = set()
    while PQ:
        steps, diag = PQ.get()

        if diag in visited:
            continue
        visited.add(diag)

        if diag == diagram:
            return steps
        
        for b in buttons:
            new_diag = deepcopy(diag)
            for key in b:
                new_diag = new_diag[:key] + flip(new_diag[key]) + new_diag[key+1:]
            PQ.put( (steps + 1, new_diag) )

    return -1


f = open('input.txt', 'r')
lines = f.readlines()

total = 0
for i, line in enumerate(lines):
    print("Processing diagram", i+1)
    diagram, *buttons_str, _ = line.strip().split(' ')
    diagram = diagram[1:-1]
    buttons = [list(map(int, b[1:-1].split(','))) for b in buttons_str]
    
    steps = Dijkstra(diagram, buttons)
    if steps == -1:
        print("Unsolvable diagram:", diagram)
        break
    total += steps

print(total)
f.close()