from collections import deque
from heapq import heappop, heappush
from itertools import combinations, product
from math import prod
from pathlib import Path

type Point = tuple[int, int]

DIRECTIONS = ((-1, 0), (1, 0), (0, -1), (0, 1))


def distances_from(
    start: Point,
    walkable: set[Point],
) -> dict[Point, int]:
    distances = {start: 0}
    queue = deque([start])

    while queue:
        y, x = queue.popleft()

        for dy, dx in DIRECTIONS:
            neighbour = (y + dy, x + dx)

            if neighbour in walkable and neighbour not in distances:
                distances[neighbour] = distances[y, x] + 1
                queue.append(neighbour)

    return distances

def minimum_assignment(costs: list[list[int]]) -> int:
    n, m = len(costs), len(costs[0])

    if n > m:
        raise ValueError("Not enough reachable shelters")

    if n == 1:
        return min(costs[0])

    infinity = (n + m + 1) * (max(map(max, costs)) + 1)

    u = [0] * (n + 1)
    v = [0] * (m + 1)
    match = [0] * (m + 1)
    way = [0] * (m + 1)

    for i in range(1, n + 1):
        match[0] = i
        j0 = 0
        best = [infinity] * (m + 1)
        used = [False] * (m + 1)

        while True:
            used[j0] = True
            i0 = match[j0]
            delta, j1 = infinity, 0

            for j in range(1, m + 1):
                if used[j]:
                    continue

                reduced = costs[i0 - 1][j - 1] - u[i0] - v[j]

                if reduced < best[j]:
                    best[j] = reduced
                    way[j] = j0

                if best[j] < delta:
                    delta, j1 = best[j], j

            for j in range(m + 1):
                if used[j]:
                    u[match[j]] += delta
                    v[j] -= delta
                else:
                    best[j] -= delta

            j0 = j1

            if match[j0] == 0:
                break

        while j0:
            j1 = way[j0]
            match[j0] = match[j1]
            j0 = j1

    return sum(
        costs[match[j] - 1][j - 1]
        for j in range(1, m + 1)
        if match[j]
    )

def minimum_instructions(region: str) -> int:
    board = {
        (y, x): tile
        for y, row in enumerate(region.splitlines())
        for x, tile in enumerate(row)
        if tile != "#"
    }

    walkable = set(board)
    robots = {
        point for point, tile in board.items() if tile == "@"
    }
    shelters = {
        point for point, tile in board.items() if tile == "S"
    }

    total = 0

    while robots:
        start = robots.pop()
        first_distances = distances_from(start, walkable)

        # Identify robots and shelters in the same component.
        others = robots & first_distances.keys()
        robots.difference_update(others)

        targets = list(shelters & first_distances.keys())

        if len(targets) < len(others) + 1:
            raise ValueError("Not enough reachable shelters")

        costs = [
            [first_distances[target] for target in targets]
        ]

        for robot in others:
            distances = distances_from(robot, walkable)
            costs.append([
                distances[target] for target in targets
            ])

        total += minimum_assignment(costs)

    return total

type State = tuple[int, ...]
type Pair = tuple[int, int]


def minimum_broadcast(region: str) -> int:
    board = {
        (y, x): tile
        for y, row in enumerate(region.splitlines())
        for x, tile in enumerate(row)
        if tile != "#"
    }

    points = sorted(board)
    ids = {point: i for i, point in enumerate(points)}

    start = tuple(
        i for i, point in enumerate(points)
        if board[point] == "@"
    )

    shelters = {
        i for i, point in enumerate(points)
        if board[point] == "S"
    }

    if not start:
        return 0

    # Precompute every possible movement.
    moves = [
        tuple(
            ids.get((y + dy, x + dx), i)
            for dy, dx in DIRECTIONS
        )
        for i, (y, x) in enumerate(points)
    ]

    def distances(sources: list[int] | set[int]) -> dict[int, int]:
        result = dict.fromkeys(sources, 0)
        queue = deque(result)

        while queue:
            position = queue.popleft()

            for destination in moves[position]:
                if destination not in result:
                    result[destination] = result[position] + 1
                    queue.append(destination)

        return result

    # Minimum distance from each position to any shelter.
    goal_distances = distances(shelters)

    if any(p not in goal_distances for p in start):
        raise ValueError("Unreachable shelter")

    areas = [set(distances([p])) for p in start]

    independent = all(
        a.isdisjoint(b)
        for a, b in combinations(areas, 2)
    )

    # Reverse movement lookup for pairwise BFS.
    reverse_moves: list[list[list[int]]] = [
        [[] for _ in points]
        for _ in DIRECTIONS
    ]

    for position, destinations in enumerate(moves):
        for direction, destination in enumerate(destinations):
            reverse_moves[direction][destination].append(position)

    # Exact minimum broadcast distances for pairs of robots.
    tables: list[tuple[int, int, dict[Pair, int]]] = []

    pair_budget = 1_000_000

    if independent:
        for i, j in combinations(range(len(start)), 2):
            size = len(areas[i]) * len(areas[j])

            if size > pair_budget:
                continue

            pair_budget -= size

            table = dict.fromkeys(
                product(
                    areas[i] & shelters,
                    areas[j] & shelters,
                ),
                0,
            )

            queue = deque(table)

            while queue:
                a, b = queue.popleft()

                for direction in range(4):
                    for previous in product(
                        reverse_moves[direction][a],
                        reverse_moves[direction][b],
                    ):
                        if previous not in table:
                            table[previous] = table[a, b] + 1
                            queue.append(previous)

            tables.append((i, j, table))

    def heuristic(state: State) -> int | None:
        estimate = max(goal_distances[p] for p in state)

        for i, j, table in tables:
            value = table.get((state[i], state[j]))

            if value is None:
                return None

            estimate = max(estimate, value)

        return estimate

    def advance(state: State, direction: int) -> State:
        if independent:
            return tuple(moves[p][direction] for p in state)

        # Process frontmost robots first to handle collisions.
        occupied = set(state)

        ordered = (
            reversed(state)
            if direction in (1, 3)
            else iter(state)
        )

        for position in ordered:
            destination = moves[position][direction]

            if destination not in occupied:
                occupied.remove(position)
                occupied.add(destination)

        return tuple(sorted(occupied))

    estimate = heuristic(start)

    if estimate is None:
        raise ValueError("No valid broadcast sequence")

    heap = [(estimate, 0, start)]
    best = {start: 0}

    while heap:
        _, negative_distance, state = heappop(heap)
        distance = -negative_distance

        if distance != best[state]:
            continue

        if all(position in shelters for position in state):
            return distance

        for direction in range(4):
            next_state = advance(state, direction)
            next_distance = distance + 1

            if (
                next_state in best
                and best[next_state] <= next_distance
            ):
                continue

            estimate = heuristic(next_state)

            if estimate is None:
                continue

            best[next_state] = next_distance

            heappush(
                heap,
                (next_distance + estimate, -next_distance, next_state),
            )

    raise ValueError("No valid broadcast sequence")


regions = Path("day10.txt").read_text().strip().split("\n\n")

# Part 1
print(prod(map(minimum_instructions, regions)))

# Part 2
print(prod(map(minimum_broadcast, regions)))
