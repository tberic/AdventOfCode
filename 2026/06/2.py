from heapq import heappop, heappush
from collections import deque


def neighbors_of_neighbors(node, except_node, edges):
    neighbors = set()
    for b in edges[node]:
        if b == except_node:
            continue
        neighbors.update(edges[b])
    return neighbors


def neighbor_not_in_set(node, neighbors, edges):
    for b in edges[node]:
        if b not in neighbors:
            return b
    return None


def update_pos(y, x, dir):
    if dir == 'L':
        return (y, x-1)
    elif dir == 'R':
        return (y, x+1)
    elif dir == 'U':
        return (y-1, x)
    elif dir == 'D':
        return (y+1, x)


def one_step(node, next_node, edges):
    all_node_neighbors = neighbors_of_neighbors(node, next_node, edges)
    node = next_node
    next_node = neighbor_not_in_set(next_node, all_node_neighbors, edges)
    return node, next_node


def go_to_end(node, next_node, dir, nconnections, edges, pos):
    y, x = pos[node]
    pos[next_node] = update_pos(y, x, dir)

    while len(edges[next_node]) > nconnections:
        print(next_node, pos[next_node])

        node, next_node = one_step(node, next_node, edges)

        y, x = pos[node]
        pos[next_node] = update_pos(y, x, dir)

    return next_node, node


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
print(node, pos[node])

left_node, node = go_to_end(node, left_node, 'L', 3, connections, pos)
print(left_node, pos[left_node])
print('EDGE, now going up')

candidates_for_up = set(connections[left_node]) - set([node])
d = dijkstra(left_node, '2', connections)
up_node = None
for c in candidates_for_up:
    e = dijkstra(c, '2', connections)
    if e < d:
        up_node = c

# go up to the corner
node = left_node
up_node, node = go_to_end(node, up_node, 'U', 2, connections, pos)

corner = up_node
print(corner, pos[corner])
print('CORNER, now going right')
print(connections[corner])

row1_start = None
row2_start = '1168'
row2_next = '747'
while True:
    print('NEW ROW')
    
    # row1_start = row2_start
    # row1_next = row2_next

    [new_row2_start] = list(set(connections[row2_start]) - set([row1_start, row2_next]))
    [new_row2_next] = list(set(connections[row2_next]) & set(connections[new_row2_start]) - set([row2_start]))
    row1_start = row2_start
    row1_next = row2_next
    row2_start = new_row2_start
    row2_next = new_row2_next
    
    if len(connections[row2_start]) == 2:
        break

    if '2026' in pos:
        break

    node = row1_start
    right_node = row1_next
    row2 = row2_start
    while True:
        print(node)
        
        y, x = pos[node]
        [row2] = list(set(connections[right_node]) & set(connections[row2]) - set([node]))
        pos[row2] = (y+1, x+1)
        pos[right_node] = (y, x+1)
        node, right_node = one_step(node, right_node, connections)

        if len(connections[right_node]) < len(connections[node]):
            break


print(pos['2026'])