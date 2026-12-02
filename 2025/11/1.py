from functools import lru_cache

graph = {}
END_NODE = 'out'

@lru_cache(None)
def count_paths(node):
    if node == END_NODE:
        return 1
    total_paths = 0
    for next_node in graph[node]:
        total_paths += count_paths(next_node)
    return total_paths


f = open('input.txt', 'r')
lines = f.readlines()

for line in lines:
    in_node, out_nodes_str = line.strip().split(': ')
    out_nodes = out_nodes_str.split(' ')
    graph.setdefault(in_node, []).extend(out_nodes)

print(count_paths('you'))
f.close()