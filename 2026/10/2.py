from collections import deque
from heapq import heappop, heappush
from itertools import product
from pathlib import Path


# A state is encoded as a mixed-radix integer. Digit i is the position of
# robot i inside its own connected component. The components in this input
# are disjoint, so robots cannot collide and we need not store the whole map
# for every state.


def robot_components(grid):
    open_tiles = {
        (row, col)
        for row, line in enumerate(grid)
        for col, tile in enumerate(line)
        if tile != "#"
    }
    components = []

    while open_tiles:
        first = open_tiles.pop()
        component = {first}
        queue = deque([first])
        while queue:
            row, col = queue.popleft()
            for drow, dcol in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                neighbour = row + drow, col + dcol
                if neighbour in open_tiles:
                    open_tiles.remove(neighbour)
                    component.add(neighbour)
                    queue.append(neighbour)

        robot = [pos for pos in component if grid[pos[0]][pos[1]] == "@"]
        shelter = [pos for pos in component if grid[pos[0]][pos[1]] == "S"]
        if robot:
            # This is true for the supplied input. It also makes the goal
            # unambiguous: one robot and one shelter per isolated component.
            assert len(robot) == len(shelter) == 1
            components.append((robot[0], shelter[0], component))

    # The order is irrelevant to the search, but sorting makes results stable.
    components.sort()
    robots = []
    for start, target, component in components:
        cells = sorted(component)
        index = {cell: i for i, cell in enumerate(cells)}
        next_position = [[0] * len(cells) for _ in range(4)]

        for i, (row, col) in enumerate(cells):
            for direction, (drow, dcol) in enumerate(
                ((-1, 0), (1, 0), (0, -1), (0, 1))
            ):
                next_position[direction][i] = index.get((row + drow, col + dcol), i)

        # predecessors[direction][destination] lists the possible positions
        # immediately before a broadcast in that direction.
        predecessors = [[[] for _ in cells] for _ in range(4)]
        for direction in range(4):
            for source, destination in enumerate(next_position[direction]):
                predecessors[direction][destination].append(source)

        robots.append((len(cells), index[start], index[target], next_position, predecessors))
    return robots


def pattern_groups(bases, limit=200_000):
    """Partition robots into patterns whose full product stays inexpensive."""
    groups = []
    current = []
    size = 1
    for robot, base in enumerate(bases):
        if current and size * base > limit:
            groups.append(tuple(current))
            current = []
            size = 1
        current.append(robot)
        size *= base
    if current:
        groups.append(tuple(current))
    return groups


def build_pattern_database(robots, group):
    """Exact remaining distance for one subset of robots, computed backwards."""
    bases = [robots[i][0] for i in group]
    places = []
    place = 1
    goal = 0
    for robot, base in zip(group, bases):
        places.append(place)
        goal += robots[robot][2] * place
        place *= base

    distance = {goal: 0}
    queue = deque([goal])
    while queue:
        state = queue.popleft()
        steps = distance[state] + 1
        positions = []
        value = state
        for base in bases:
            positions.append(value % base)
            value //= base

        for direction in range(4):
            choices = [
                robots[robot][4][direction][position]
                for robot, position in zip(group, positions)
            ]
            for previous in product(*choices):
                prior_state = sum(pos * place for pos, place in zip(previous, places))
                if prior_state not in distance:
                    distance[prior_state] = steps
                    queue.append(prior_state)
    return group, places, distance


def minimum_broadcasts(grid):
    robots = robot_components(grid)
    bases = [robot[0] for robot in robots]
    places = []
    place = 1
    start = 0
    goal = 0
    for base, robot in zip(bases, robots):
        places.append(place)
        start += robot[1] * place
        goal += robot[2] * place
        place *= base

    patterns = [
        build_pattern_database(robots, group)
        for group in pattern_groups(bases)
    ]

    # For fast heuristic evaluation, record the contribution of every full
    # state digit to each pattern-state integer.
    memberships = [[] for _ in robots]
    for pattern_number, (group, pattern_places, _) in enumerate(patterns):
        for robot, pattern_place in zip(group, pattern_places):
            memberships[robot].append((pattern_number, pattern_place))

    def heuristic(state):
        pattern_states = [0] * len(patterns)
        value = state
        for robot, base in enumerate(bases):
            position = value % base
            value //= base
            for pattern_number, pattern_place in memberships[robot]:
                pattern_states[pattern_number] += position * pattern_place

        # Every pattern receives the same broadcasts, therefore the longest
        # exact subset distance is an admissible A* lower bound.
        return max(
            distance[pattern_state]
            for pattern_state, (_, _, distance) in zip(pattern_states, patterns)
        )

    frontier = [(heuristic(start), 0, start)]
    best = {start: 0}
    while frontier:
        _, steps, state = heappop(frontier)
        if steps != best[state]:
            continue
        if state == goal:
            return steps

        positions = []
        value = state
        for base in bases:
            positions.append(value % base)
            value //= base

        next_steps = steps + 1
        for direction in range(4):
            next_state = sum(
                robots[robot][3][direction][position] * place
                for robot, (position, place) in enumerate(zip(positions, places))
            )
            if next_steps < best.get(next_state, float("inf")):
                best[next_state] = next_steps
                heappush(frontier, (next_steps + heuristic(next_state), next_steps, next_state))

    raise ValueError("No broadcast sequence reaches every shelter")


def main():
    maps = Path("input.txt").read_text().strip().split("\n\n")
    answer = 1
    for text in maps:
        steps = minimum_broadcasts(text.splitlines())
        print(steps)
        answer *= steps
    print(answer)


if __name__ == "__main__":
    main()
