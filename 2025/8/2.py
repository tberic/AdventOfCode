def dist_2(p1, p2):
    return (p1[0]-p2[0])**2 + (p1[1]-p2[1])**2 + (p1[2]-p2[2])**2

def find_components(V, E):
    visited = set()
    components = []

    def dfs(v, comp):
        visited.add(v)
        comp.append(v)
        for neighbor in E.get(v, []):
            if neighbor not in visited:
                dfs(neighbor, comp)

    for v in range(len(V)):
        if v not in visited:
            comp = []
            dfs(v, comp)
            components.append(comp)

    # for i, comp in enumerate(components):
    #     print(f"Component {i}:")
    #     for v in comp:
    #         print(f"  Vertex {v}: {V[v]}")

    return components


f = open('input.txt', 'r')
lines = f.readlines()

V = [tuple(map(int, line.strip().split(','))) for line in lines]
E = {}
dist_pairs = [ (i, j, dist_2(V[i], V[j])) for i in range(len(V)) for j in range(i+1, len(V)) ]
dist_pairs.sort(key=lambda x: x[2])

NUM_OF_STEPS = 8479
for step in range(NUM_OF_STEPS):
    E.setdefault(dist_pairs[step][0], []).append(dist_pairs[step][1])
    E.setdefault(dist_pairs[step][1], []).append(dist_pairs[step][0])

comp = find_components(V, E)
print(len(comp))

print(V[dist_pairs[NUM_OF_STEPS-1][0]][0] * V[dist_pairs[NUM_OF_STEPS-1][1]][0])

f.close()