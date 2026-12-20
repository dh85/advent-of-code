from collections import defaultdict, deque
from pathlib import Path

type Position = tuple[int, int]
type Portals = dict[str, list[Position]]

DIRECTIONS = [
    (0, -1),
    (0, 1),
    (-1, 0),
    (1, 0),
]


def parse_maze(data: str) -> tuple[set[Position], Portals]:
    grid = {
        (x, y): tile
        for y, row in enumerate(data.splitlines())
        for x, tile in enumerate(row)
    }

    passages = {
        position
        for position, tile in grid.items()
        if tile == "."
    }

    portals: Portals = defaultdict(list)

    for x, y in passages:
        for dx, dy in DIRECTIONS:
            first = grid.get((x + dx, y + dy), " ")
            second = grid.get((x + 2 * dx, y + 2 * dy), " ")

            if not (first.isupper() and second.isupper()):
                continue

            if dx < 0 or dy < 0:
                label = second + first
            else:
                label = first + second

            portals[label].append((x, y))
            break

    return passages, portals


def portal_connections(portals: Portals) -> dict[Position, Position]:
    connections: dict[Position, Position] = {}

    for label, positions in portals.items():
        if label in ("AA", "ZZ"):
            continue

        first, second = positions

        connections[first] = second
        connections[second] = first

    return connections


def shortest_path(passages: set[Position], portals: Portals) -> int:
    start, = portals["AA"]
    target, = portals["ZZ"]

    connections = portal_connections(portals)

    queue = deque([(start, 0)])
    visited = {start}

    while queue:
        position, distance = queue.popleft()

        if position == target:
            return distance

        x, y = position

        neighbours = [
            (x + dx, y + dy)
            for dx, dy in DIRECTIONS
        ]

        if position in connections:
            neighbours.append(connections[position])

        for neighbour in neighbours:
            if neighbour not in passages or neighbour in visited:
                continue

            visited.add(neighbour)
            queue.append((neighbour, distance + 1))

    raise ValueError("No path to the exit")

def find_outer_portals(
    passages: set[Position],
    portals: Portals,
) -> set[Position]:
    min_x = min(x for x, _ in passages)
    max_x = max(x for x, _ in passages)
    min_y = min(y for _, y in passages)
    max_y = max(y for _, y in passages)

    return {
        (x, y)
        for positions in portals.values()
        for x, y in positions
        if x in (min_x, max_x) or y in (min_y, max_y)
    }

def shortest_recursive_path(
    passages: set[Position],
    portals: Portals,
) -> int:
    start, = portals["AA"]
    target, = portals["ZZ"]

    connections = portal_connections(portals)
    outer = find_outer_portals(passages, portals)

    # AA and ZZ are special entrances, not ordinary portals.
    outer -= {start, target}

    queue = deque([(start, 0, 0)])
    visited = {(start, 0)}

    while queue:
        position, level, distance = queue.popleft()

        if position == target and level == 0:
            return distance

        x, y = position

        neighbours = [
            ((x + dx, y + dy), level)
            for dx, dy in DIRECTIONS
        ]

        # Portal movement changes the recursion level.
        if position in connections:
            new_level = level + (
                -1 if position in outer else 1
            )

            if new_level >= 0:
                neighbours.append(
                    (connections[position], new_level)
                )

        for neighbour, new_level in neighbours:
            if neighbour not in passages:
                continue

            # Outer portals are walls at level zero.
            if new_level == 0 and neighbour in outer:
                continue

            # AA and ZZ are walls at deeper levels.
            if new_level > 0 and neighbour in (start, target):
                continue

            state = (neighbour, new_level)

            if state in visited:
                continue

            visited.add(state)
            queue.append(
                (neighbour, new_level, distance + 1)
            )

    raise ValueError("No recursive path to the exit")

passages, portals = parse_maze(
    Path("day20.txt").read_text()
)

print(f"Part 1: {shortest_path(passages, portals)}")
print(f"Part 2: {shortest_recursive_path(passages, portals)}")
