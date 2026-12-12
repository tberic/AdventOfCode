from collections import deque


def printout(grid):
    m = len(grid)
    n = len(grid[0])
    for i in range(m):
        for j in range(n):
            print(grid[i][j], end='')
        print()


PIPE_DIRECTIONS = {
    '|': {(-1, 0), (1, 0)},
    '-': {(0, -1), (0, 1)},
    'L': {(-1, 0), (0, 1)},
    'J': {(-1, 0), (0, -1)},
    '7': {(1, 0), (0, -1)},
    'F': {(1, 0), (0, 1)},
}
DIRECTIONS = ((-1, 0), (1, 0), (0, -1), (0, 1))


def deduce_traces(grid):
    if not grid or not grid[0]:
        raise ValueError("Grid must not be empty")

    height = len(grid)
    width = len(grid[0])
    if any(len(row) != width for row in grid):
        raise ValueError("Grid rows must all have the same width")

    domains = {}
    for row in range(height):
        for col in range(width):
            tile = grid[row][col]
            if tile == '#':
                continue
            if tile == '.':
                domains[(row, col)] = set(PIPE_DIRECTIONS)
            elif tile in PIPE_DIRECTIONS:
                domains[(row, col)] = {tile}
            else:
                raise ValueError(f"Unknown tile {tile!r} at {(row, col)}")

    if not domains:
        raise ValueError("Board has no trace tiles")

    def adjacent_cells(cell):
        row, col = cell
        for dr, dc in DIRECTIONS:
            neighbor_row = row + dr
            neighbor_col = col + dc
            if (
                0 <= neighbor_row < height
                and 0 <= neighbor_col < width
                and grid[neighbor_row][neighbor_col] != '#'
            ):
                yield neighbor_row, neighbor_col

    def propagate(initial_cells, trail):
        queue = deque()
        queued = set()

        def enqueue(cell):
            if cell not in queued:
                queue.append(cell)
                queued.add(cell)

        for cell in initial_cells:
            enqueue(cell)

        while queue:
            row, col = queue.popleft()
            queued.remove((row, col))
            domain = domains[(row, col)]
            valid_shapes = set()

            for shape in domain:
                valid = True
                for dr, dc in DIRECTIONS:
                    neighbor_row = row + dr
                    neighbor_col = col + dc
                    connects = (dr, dc) in PIPE_DIRECTIONS[shape]

                    if not (
                        0 <= neighbor_row < height
                        and 0 <= neighbor_col < width
                    ) or grid[neighbor_row][neighbor_col] == '#':
                        if connects:
                            valid = False
                            break
                    else:
                        neighbor_domain = domains[(neighbor_row, neighbor_col)]
                        if not any(
                            connects
                            == ((-dr, -dc) in PIPE_DIRECTIONS[neighbor_shape])
                            for neighbor_shape in neighbor_domain
                        ):
                            valid = False
                            break

                if valid:
                    valid_shapes.add(shape)

            if not valid_shapes:
                return False
            if valid_shapes != domain:
                trail.append(((row, col), domain))
                domains[(row, col)] = valid_shapes
                for neighbor in adjacent_cells((row, col)):
                    enqueue(neighbor)

        return single_circuit_still_possible()

    def single_circuit_still_possible():
        possible_directions = {}
        forced_directions = {}
        for cell, domain in domains.items():
            shape_directions = [PIPE_DIRECTIONS[shape] for shape in domain]
            possible = set()
            forced = set(shape_directions[0])
            for directions in shape_directions:
                possible.update(directions)
                forced.intersection_update(directions)
            possible_directions[cell] = possible
            forced_directions[cell] = forced

        graph = {cell: set() for cell in domains}
        for (row, col), directions in forced_directions.items():
            for dr, dc in directions:
                neighbor = (row + dr, col + dc)
                if (
                    neighbor not in domains
                    or (-dr, -dc) not in forced_directions[neighbor]
                ):
                    return False
                graph[(row, col)].add(neighbor)

        visited = set()
        for start in domains:
            if start in visited:
                continue
            component = set()
            stack = [start]
            visited.add(start)
            while stack:
                cell = stack.pop()
                component.add(cell)
                for neighbor in graph[cell]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        stack.append(neighbor)

            if len(component) < len(domains) and all(
                len(graph[cell]) == 2 for cell in component
            ):
                return False

        start = next(iter(domains))
        visited = {start}
        stack = [start]

        while stack:
            row, col = stack.pop()
            for dr, dc in DIRECTIONS:
                neighbor = (row + dr, col + dc)
                if neighbor not in domains or neighbor in visited:
                    continue
                if (
                    (dr, dc) in possible_directions[(row, col)]
                    and (-dr, -dc) in possible_directions[neighbor]
                ):
                    visited.add(neighbor)
                    stack.append(neighbor)

        return len(visited) == len(domains)

    if not propagate(domains, []):
        raise ValueError("The grid has no valid trace arrangement")

    def search():
        ambiguous = [
            (cell, domain)
            for cell, domain in domains.items()
            if len(domain) > 1
        ]
        if not ambiguous:
            return {
                cell: next(iter(domain))
                for cell, domain in domains.items()
            }

        cell, domain = min(
            ambiguous,
            key=lambda item: (
                len(item[1]),
                -sum(
                    len(domains[neighbor]) > 1
                    for neighbor in adjacent_cells(item[0])
                ),
            ),
        )
        for shape in sorted(domain):
            trail = [(cell, domain)]
            domains[cell] = {shape}
            if propagate(adjacent_cells(cell), trail):
                solution = search()
                if solution is not None:
                    return solution
            for changed_cell, old_domain in reversed(trail):
                domains[changed_cell] = old_domain

        return None

    solution = search()
    if solution is None:
        raise ValueError("No single-circuit trace arrangement exists")

    for (row, col), shape in solution.items():
        grid[row][col] = shape

    return grid


with open('input.txt') as f:
    grid = [list(line.strip()) for line in f]
deduce_traces(grid)



cost = { '.': 0, '#': 0, '|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13 }

total_cost = 0
circuits_left = 0
for i in range(len(grid)):
    for j in range(len(grid[i])):
        total_cost += cost[grid[i][j]] * (1 + i + j * 1000)
        if grid[i][j] in '.':
            circuits_left += 1
        print(grid[i][j], end='')
    print()

print(circuits_left)
print(total_cost)