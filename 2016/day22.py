import re
from bisect import bisect_left
from dataclasses import dataclass
from heapq import heappop, heappush
from pathlib import Path

type Point = tuple[int, int]

type State = tuple[Point, Point]

type QueueEntry = tuple[int, int, State]

DIRECTIONS = ((1, 0), (-1, 0), (0, 1), (0, -1))


@dataclass(frozen=True)
class Node:
    x: int
    y: int
    size: int
    used: int
    avail: int


def parse_nodes(text: str) -> list[Node]:
    pattern = re.compile(
        r"/dev/grid/node-x(\d+)-y(\d+)\s+"
        r"(\d+)T\s+(\d+)T\s+(\d+)T"
    )

    return [Node(*map(int, match)) for match in pattern.findall(text)]


def count_viable_pairs(nodes: list[Node]) -> int:
    capacities = sorted(node.avail for node in nodes)
    total = 0

    for node in nodes:
        if node.used == 0:
            continue

        # Count destinations with sufficient available space.
        total += len(nodes) - bisect_left(capacities, node.used)

        # Exclude the source node itself, if counted.
        if node.used <= node.avail:
            total -= 1

    return total


def manhattan(a: Point, b: Point) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def minimum_moves(nodes: list[Node]) -> int:
    grid = {(node.x, node.y): node for node in nodes}

    target: Point = (0, 0)
    goal = max(
        (point for point in grid if point[1] == 0),
        key=lambda point: point[0],
    )

    empty_nodes = [node for node in nodes if node.used == 0]

    if len(empty_nodes) != 1:
        raise ValueError("Expected exactly one empty node")

    empty_node = empty_nodes[0]
    empty: Point = (empty_node.x, empty_node.y)

    # Classify ordinary nodes and potentially immovable walls.
    mobile = {point for point, node in grid.items() if node.used <= empty_node.size}

    walls = grid.keys() - mobile

    if goal not in mobile or target not in mobile:
        raise ValueError("Goal or target is blocked")

    if goal == target:
        return 0

    # Validate that the sliding-puzzle abstraction is exact.
    loads = [grid[p].used for p in mobile if grid[p].used]
    min_size = min(grid[p].size for p in mobile)
    max_size = max(grid[p].size for p in mobile)

    if max(loads) > min_size:
        raise ValueError("Mobile nodes are not interchangeable")

    if 2 * min(loads) <= max_size:
        raise ValueError("Data may fit into non-empty mobile nodes")

    for wall in walls:
        if grid[wall].used <= max_size:
            raise ValueError("A wall may be movable")

        if grid[wall].avail >= min(loads):
            raise ValueError("A wall may receive mobile data")

        x, y = wall

        for dx, dy in DIRECTIONS:
            neighbour = (x + dx, y + dy)

            if neighbour in walls and grid[wall].used <= grid[neighbour].avail:
                raise ValueError("Data may move between walls")

    # Precompute valid movements.
    neighbours = {
        (x, y): [
            (x + dx, y + dy) for dx, dy in DIRECTIONS if (x + dx, y + dy) in mobile
        ]
        for x, y in mobile
    }

    def heuristic(state: State) -> int:
        empty, goal = state

        if goal == target:
            return 0

        return manhattan(goal, target) + max(0, manhattan(empty, goal) - 1)

    start: State = (empty, goal)

    queue: list[QueueEntry] = [(heuristic(start), 0, start)]
    best: dict[State, int] = {start: 0}

    while queue:
        _, negative_steps, state = heappop(queue)
        steps = -negative_steps

        if steps != best[state]:
            continue

        empty, goal = state

        if goal == target:
            return steps

        for source in neighbours[empty]:
            # Moving data into the empty node makes
            # the source node empty.
            next_goal = empty if source == goal else goal

            next_state: State = (source, next_goal)
            next_steps = steps + 1

            if next_state in best and best[next_state] <= next_steps:
                continue

            best[next_state] = next_steps

            heappush(
                queue,
                (
                    next_steps + heuristic(next_state),
                    -next_steps,
                    next_state,
                ),
            )

    raise ValueError("No route to the target node")


def part1(data: str) -> int:
    nodes = parse_nodes(data)

    return count_viable_pairs(nodes)


def part2(data: str) -> int:
    nodes = parse_nodes(data)

    return minimum_moves(nodes)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
