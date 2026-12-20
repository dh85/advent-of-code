from collections import deque
from functools import cache
from pathlib import Path

type Point = tuple[int, int]

DIRECTIONS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def distances_from(
    start: Point,
    walkable: set[Point],
) -> dict[Point, int]:
    distances: dict[Point, int] = {start: 0}
    queue: deque[Point] = deque([start])

    while queue:
        x, y = queue.popleft()

        for dx, dy in DIRECTIONS:
            neighbour = (x + dx, y + dy)

            if neighbour in walkable and neighbour not in distances:
                distances[neighbour] = distances[x, y] + 1
                queue.append(neighbour)

    return distances


def distance_matrix(grid: list[str]) -> list[list[int]]:
    walkable = {
        (x, y)
        for y, row in enumerate(grid)
        for x, tile in enumerate(row)
        if tile != "#"
    }

    locations = {
        int(tile): (x, y)
        for y, row in enumerate(grid)
        for x, tile in enumerate(row)
        if tile.isdecimal()
    }

    points = [locations[i] for i in sorted(locations)]

    return [
        [distances[point] for point in points]
        for start in points
        for distances in [distances_from(start, walkable)]
    ]


def shortest_route(
    distances: list[list[int]],
    return_to_start: bool = False,
) -> int:
    count = len(distances)

    @cache
    def visit(current: int, remaining: int) -> int:
        if remaining == 0:
            return distances[current][0] if return_to_start else 0

        return min(
            distances[current][destination]
            + visit(destination, remaining ^ (1 << destination))
            for destination in range(1, count)
            if remaining & (1 << destination)
        )

    # All numbered locations except location zero.
    remaining = ((1 << count) - 1) ^ 1

    return visit(0, remaining)


def part1(data: str) -> int:
    grid = data.splitlines()

    distances = distance_matrix(grid)

    return shortest_route(distances)


def part2(data: str) -> int:
    grid = data.splitlines()

    distances = distance_matrix(grid)

    return shortest_route(distances, return_to_start=True)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
