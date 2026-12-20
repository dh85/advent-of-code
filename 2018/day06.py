from bisect import bisect_left
from collections import Counter
from pathlib import Path

Point = tuple[int, int]


def closest_point(x: int, y: int, points: list[Point]) -> int | None:
    best_distance = float("inf")
    closest: int | None = None

    for i, (px, py) in enumerate(points):
        distance = abs(x - px) + abs(y - py)

        if distance < best_distance:
            best_distance = distance
            closest = i
        elif distance == best_distance:
            closest = None

    return closest


def largest_finite_area(points: list[Point]) -> int:
    min_x = min(x for x, _ in points)
    max_x = max(x for x, _ in points)
    min_y = min(y for _, y in points)
    max_y = max(y for _, y in points)

    areas: Counter[int] = Counter()
    infinite: set[int] = set()

    for y in range(min_y, max_y + 1):
        for x in range(min_x, max_x + 1):
            closest = closest_point(x, y, points)

            if closest is None:
                continue

            areas[closest] += 1

            if x in (min_x, max_x) or y in (min_y, max_y):
                infinite.add(closest)

    return max(
        (area for point, area in areas.items() if point not in infinite),
        default=0,
    )


def safe_region(points: list[Point], limit: int = 10_000) -> int:
    if limit <= 0:
        return 0

    xs = [x for x, _ in points]
    ys = [y for _, y in points]

    margin = (limit - 1) // len(points)

    x_distances = [
        sum(abs(x - px) for px in xs)
        for x in range(min(xs) - margin, max(xs) + margin + 1)
    ]

    y_distances = sorted(
        sum(abs(y - py) for py in ys)
        for y in range(min(ys) - margin, max(ys) + margin + 1)
    )

    return sum(
        bisect_left(y_distances, limit - x_distance) for x_distance in x_distances
    )


def part1(data: str) -> int:
    points: list[Point] = []

    for line in data.splitlines():
        x, y = map(int, line.split(","))
        points.append((x, y))

    return largest_finite_area(points)


def part2(data: str) -> int:
    points: list[Point] = []

    for line in data.splitlines():
        x, y = map(int, line.split(","))
        points.append((x, y))

    return safe_region(points)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
