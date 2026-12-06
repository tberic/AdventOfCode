from heapq import heappop, heappush
from collections import deque


def neighbors_of_neighbors(node, except_node, edges):
    neighbors = set()
    for b in edges[node]:
        if b == except_node:
            continue
        neighbors.update(connections[b])
    return neighbors


def neighbor_not_in_set(node, neighbors, edges):
    for b in edges[node]:
        if b not in neighbors:
            return b
    return None


def dijkstra(a, b, edges):
    distances = {a: 0}
    queue = [(0, a)]

    while queue:
        distance, node = heappop(queue)

        if distance > distances[node]:
            continue

        if node == b:
            return distance

        for edge in edges.get(node, []):
            if isinstance(edge, tuple):
                neighbor, weight = edge
            else:
                neighbor, weight = edge, 1

            new_distance = distance + weight
            if new_distance < distances.get(neighbor, float("inf")):
                distances[neighbor] = new_distance
                heappush(queue, (new_distance, neighbor))

    return None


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

# first we reconstruct the frame starting from node '1'
pos = {'1': (47, 30), '2': (29, 59), '3': (56, 35)}
d2 = dijkstra('1', '2', connections)
d3 = dijkstra('1', '3', connections)
left_node = None
for b in connections['1']:
    e2 = dijkstra(b, '2', connections)
    e3 = dijkstra(b, '3', connections)
    if e2 > d2 and e3 > d3:
        left_node = b

# go left to the edge
node = '1'
y, x = pos[node]
pos[left_node] = (y, x-1)

while len(connections[left_node]) == 4:
    print(left_node, pos[left_node])

    all_node_neighbors = neighbors_of_neighbors(node, left_node, connections)
    node = left_node
    left_node = neighbor_not_in_set(left_node, all_node_neighbors, connections)

    y, x = pos[node]
    pos[left_node] = (y, x-1)

print(left_node, pos[left_node])
print('EDGE, now going up')

candidates_for_up = set(connections[left_node]) - set([node])
d = dijkstra(left_node, '2', connections)
up_node = None
for c in candidates_for_up:
    e = dijkstra(c, '2', connections)
    if e < d:
        up_node = c
print(up_node)

# go up to the corner
node = left_node
y, x = pos[node]
pos[up_node] = (y-1, x)

while len(connections[up_node]) > 2:
    print(up_node, pos[up_node])
    
    all_node_neighbors = neighbors_of_neighbors(node, up_node, connections)
    node = up_node
    up_node = neighbor_not_in_set(up_node, all_node_neighbors, connections)

    y, x = pos[node]
    pos[up_node] = (y-1, x)    

print(up_node, pos[up_node])
print('CORNER, now going right')

corner = up_node
print(connections[corner])


# go right to the other corner
node = '1168'
right_node = '747'
y, x = pos[node]
pos[right_node] = (y, x+1)

while len(connections[right_node]) > 2:
    print(right_node, pos[right_node])
    
    all_node_neighbors = neighbors_of_neighbors(node, right_node, connections)
    node = right_node
    right_node = neighbor_not_in_set(right_node, all_node_neighbors, connections)

    y, x = pos[node]
    pos[right_node] = (y, x+1)    


print(right_node, pos[right_node])
print('CORNER, now going down')

corner = right_node
print(connections[corner])


# go down to the other corner
node = '145'
down_node = '1255'
y, x = pos[node]
pos[down_node] = (y+1, x)

while len(connections[down_node]) > 2:
    print(down_node, pos[down_node])
    
    all_node_neighbors = neighbors_of_neighbors(node, down_node, connections)
    node = down_node
    down_node = neighbor_not_in_set(down_node, all_node_neighbors, connections)

    y, x = pos[node]
    pos[down_node] = (y+1, x)

print(down_node, pos[down_node])
print('CORNER, now going left')
corner = down_node
print(connections[corner])


# go left to the other corner
node = '844'
down_node = '1320'
y, x = pos[node]
pos[left_node] = (y, x-1)

while len(connections[left_node]) > 2:
    print(left_node, pos[left_node])
    
    all_node_neighbors = neighbors_of_neighbors(node, left_node, connections)
    node = left_node
    left_node = neighbor_not_in_set(left_node, all_node_neighbors, connections)

    y, x = pos[node]
    pos[left_node] = (y, x-1)

print(left_node, pos[left_node])
print('CORNER, now going up')
corner = left_node
print(connections[corner])
