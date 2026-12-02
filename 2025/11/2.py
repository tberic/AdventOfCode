from functools import lru_cache

graph = {}
END_NODE = 'out'
MUST_VISIT = ['dac', 'fft']

@lru_cache(None)
def count_paths(node, visited_dac, visited_fft):
    if node == END_NODE and visited_dac and visited_fft:
        return 1
    elif node == END_NODE:
        return 0
    
    if node == 'dac':
        visited_dac = True
    if node == 'fft':
        visited_fft = True

    total_paths = 0
    for next_node in graph[node]:
        total_paths += count_paths(next_node, visited_dac, visited_fft)
    return total_paths


f = open('input.txt', 'r')
lines = f.readlines()

for line in lines:
    in_node, out_nodes_str = line.strip().split(': ')
    out_nodes = out_nodes_str.split(' ')
    graph.setdefault(in_node, []).extend(out_nodes)

print(count_paths('svr', False, False))
f.close()