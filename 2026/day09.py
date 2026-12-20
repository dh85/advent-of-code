from collections import deque
from pathlib import Path

NORTH, EAST, SOUTH, WEST = 1, 2, 4, 8

CONNECTIONS = {
    "|": NORTH | SOUTH,
    "-": EAST | WEST,
    "F": SOUTH | EAST,
    "7": SOUTH | WEST,
    "L": NORTH | EAST,
    "J": NORTH | WEST,
    "#": 0,
}

PRINT_TIMES = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

# Row offset, column offset, direction, opposite direction
DIRECTIONS = (
    (-1, 0, NORTH, SOUTH),
    (0, 1, EAST, WEST),
    (1, 0, SOUTH, NORTH),
    (0, -1, WEST, EAST),
)


def repair(grid: list[list[str]]) -> list[list[str]]:
    height, width = len(grid), len(grid[0])

    queue = deque(
        (y, x)
        for y in range(height)
        for x in range(width)
        if grid[y][x] == "."
    )

    while queue:
        y, x = queue.popleft()

        if grid[y][x] != ".":
            continue

        required = 0
        blocked = 0

        for dy, dx, direction, opposite in DIRECTIONS:
            ny, nx = y + dy, x + dx

            if not (0 <= ny < height and 0 <= nx < width):
                blocked |= direction
                continue

            neighbour = grid[ny][nx]

            if neighbour == ".":
                continue

            if CONNECTIONS[neighbour] & opposite:
                required |= direction
            else:
                blocked |= direction

        candidates = [
            tile
            for tile in PRINT_TIMES
            if CONNECTIONS[tile] & required == required
            and not CONNECTIONS[tile] & blocked
        ]

        if not candidates:
            raise ValueError(f"No valid trace at ({x}, {y})")

        if len(candidates) != 1:
            continue

        grid[y][x] = candidates[0]

        # Reconsider neighbouring damaged traces.
        for dy, dx, _, _ in DIRECTIONS:
            ny, nx = y + dy, x + dx

            if (
                0 <= ny < height
                and 0 <= nx < width
                and grid[ny][nx] == "."
            ):
                queue.append((ny, nx))

    return grid


def print_time(grid: list[list[str]]) -> int:
    return sum(
        PRINT_TIMES.get(tile, 0) * (1 + y + 1000 * x)
        for y, row in enumerate(grid)
        for x, tile in enumerate(row)
    )

def find_root(parent: list[int], u: int) -> int:
    while parent[u] != u:
        parent[u] = parent[parent[u]]
        u = parent[u]

    return u

def complete(grid: list[list[str]]) -> list[list[str]]:
    cells = [
        (y, x)
        for y, row in enumerate(grid)
        for x, tile in enumerate(row)
        if tile != "#"
    ]

    ids = {cell: i for i, cell in enumerate(cells)}
    total = len(cells)

    edges: list[tuple[int, int]] = []
    adjacent: list[list[tuple[int, int]]] = [
        [] for _ in cells
    ]

    # Construct all possible connections.
    for u, (y, x) in enumerate(cells):
        for dy, dx, direction, opposite in DIRECTIONS:
            v = ids.get((y + dy, x + dx))

            if v is not None and u < v:
                edge = len(edges)
                edges.append((u, v))
                adjacent[u].append((edge, direction))
                adjacent[v].append((edge, opposite))

    # Connection states:
    #  0 = undecided
    #  1 = connected
    # -1 = blocked
    initial = [0] * len(edges)

    # Apply the existing trace shapes.
    for u, (y, x) in enumerate(cells):
        tile = grid[y][x]

        if tile == ".":
            continue

        mask = CONNECTIONS[tile]
        available = sum(d for _, d in adjacent[u])

        if mask & ~available:
            raise ValueError(f"Invalid trace at ({x}, {y})")

        for edge, direction in adjacent[u]:
            value = 1 if mask & direction else -1

            if initial[edge] not in (0, value):
                raise ValueError("Conflicting traces")

            initial[edge] = value

    def propagate(state: list[int]) -> bool:
        queue = deque(range(total))

        while True:
            # Enforce exactly two connections per tile.
            while queue:
                u = queue.popleft()

                connected = sum(
                    state[e] == 1 for e, _ in adjacent[u]
                )

                unknown = [
                    e for e, _ in adjacent[u]
                    if state[e] == 0
                ]

                needed = 2 - connected

                if not 0 <= needed <= len(unknown):
                    return False

                if needed == 0 or needed == len(unknown):
                    value = 1 if needed else -1

                    for edge in unknown:
                        state[edge] = value
                        queue.extend(edges[edge])

            # Union-Find: identify connected components.
            parent = list(range(total))
            sizes = [1] * total

            for edge, (u, v) in enumerate(edges):
                if state[edge] != 1:
                    continue

                a, b = find_root(parent, u), find_root(parent, v)

                if a == b:
                    # A closed loop must contain every tile.
                    if sizes[a] != total:
                        return False

                    continue

                # Union by component size.
                if sizes[a] < sizes[b]:
                    a, b = b, a

                parent[b] = a
                sizes[a] += sizes[b]

            # Block connections that would create smaller loops.
            for edge, (u, v) in enumerate(edges):
                if state[edge] != 0:
                    continue

                a, b = find_root(parent, u), find_root(parent, v)

                if a == b and sizes[a] < total:
                    state[edge] = -1
                    queue.extend((u, v))

            if not queue:
                return True

    # Backtracking, only when propagation cannot resolve everything.
    stack = [initial]

    while stack:
        state = stack.pop()

        if not propagate(state):
            continue

        # Prefer the tile with the fewest undecided connections.
        options: list[int] = []

        for incident in adjacent:
            unknown = [
                e for e, _ in incident
                if state[e] == 0
            ]

            if unknown and (
                not options or len(unknown) < len(options)
            ):
                options = unknown

        if not options:
            # Convert the completed connections back into traces.
            shapes = {
                CONNECTIONS[tile]: tile
                for tile in PRINT_TIMES
            }

            for u, (y, x) in enumerate(cells):
                mask = sum(
                    direction
                    for edge, direction in adjacent[u]
                    if state[edge] == 1
                )

                grid[y][x] = shapes[mask]

            return grid

        # Try both possible states for an undecided connection.
        edge = options[0]

        for value in (-1, 1):
            branch = state.copy()
            branch[edge] = value
            stack.append(branch)

    raise ValueError("No single connected circuit found")


grid = [
    list(line)
    for line in Path("day09.txt").read_text().splitlines()
]

# Part 1
repaired = repair(grid)
print(print_time(repaired))

# Part 2
completed = complete(repaired)
print(print_time(completed))
