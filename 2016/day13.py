from collections import deque
from functools import cache
from pathlib import Path

type Point = tuple[int, int]

DIRECTIONS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def solve(data: str) -> tuple[int, int]:
    favorite = int(data.strip())

    @cache
    def is_open(x: int, y: int) -> bool:
        if x < 0 or y < 0:
            return False

        number = x * x + 3 * x + 2 * x * y + y + y * y + favorite

        return number.bit_count() % 2 == 0

    def explore(
        start: Point,
        target: Point,
        limit: int = 50,
    ) -> tuple[int, int]:
        queue: deque[tuple[Point, int]] = deque([(start, 0)])
        visited: set[Point] = {start}

        shortest: int | None = None
        reachable = 0

        while queue:
            (x, y), steps = queue.popleft()

            if steps <= limit:
                reachable += 1

            if (x, y) == target:
                shortest = steps

            # Both answers are known.
            if shortest is not None and steps >= limit:
                return shortest, reachable

            for dx, dy in DIRECTIONS:
                neighbour = (x + dx, y + dy)

                if neighbour not in visited and is_open(*neighbour):
                    visited.add(neighbour)
                    queue.append((neighbour, steps + 1))

        if shortest is None:
            raise ValueError("No path to target")

        return shortest, reachable

    part1, part2 = explore((1, 1), (31, 39))

    return part1, part2


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    answer1, answer2 = solve(data)
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")
