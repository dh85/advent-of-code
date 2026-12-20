import re
from pathlib import Path

Point = tuple[int, int, int, int]

Position = tuple[int, int]


def parse_points(data: str) -> list[Point]:
    points: list[Point] = []

    for line in data.splitlines():
        x, y, vx, vy = map(int, re.findall(r"-?\d+", line))
        points.append((x, y, vx, vy))

    return points


def positions_at(points: list[Point], time: int) -> list[Position]:
    return [(x + vx * time, y + vy * time) for x, y, vx, vy in points]


def spread(points: list[Point], time: int) -> int:
    positions = positions_at(points, time)

    xs = [x for x, _ in positions]
    ys = [y for _, y in positions]

    return max(xs) - min(xs) + max(ys) - min(ys)


def find_alignment(points: list[Point]) -> int:
    low, high = 0, 1

    # Exponential search for an upper bound.
    while spread(points, high + 1) < spread(points, high):
        high *= 2

    # Binary search for the minimum spread.
    while low < high:
        middle = (low + high) // 2

        if spread(points, middle + 1) < spread(points, middle):
            low = middle + 1
        else:
            high = middle

    return low


def render(positions: list[Position]) -> str:
    occupied = set(positions)

    min_x = min(x for x, _ in positions)
    max_x = max(x for x, _ in positions)
    min_y = min(y for _, y in positions)
    max_y = max(y for _, y in positions)

    return "\n".join(
        "".join("#" if (x, y) in occupied else "." for x in range(min_x, max_x + 1))
        for y in range(min_y, max_y + 1)
    )


def solve(data: str) -> tuple[str, int]:
    points = parse_points(data)

    time = find_alignment(points)

    answer1 = render(positions_at(points, time))

    return answer1, time


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    answer1, answer2 = solve(data)
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")
