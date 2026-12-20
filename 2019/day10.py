from collections import defaultdict, deque
from collections.abc import Iterator
from itertools import islice
from math import atan2, gcd, tau
from pathlib import Path

type Position = tuple[int, int]


def parse_asteroids(data: str) -> list[Position]:
    return [
        (x, y)
        for y, row in enumerate(data.strip().splitlines())
        for x, cell in enumerate(row)
        if cell == "#"
    ]


def direction(origin: Position, target: Position) -> Position:
    dx = target[0] - origin[0]
    dy = target[1] - origin[1]

    divisor = gcd(dx, dy)

    return dx // divisor, dy // divisor


def visible_count(
    station: Position,
    asteroids: list[Position],
) -> int:
    return len(
        {direction(station, asteroid) for asteroid in asteroids if asteroid != station}
    )


def best_station(
    asteroids: list[Position],
) -> tuple[Position, int]:
    return max(
        ((station, visible_count(station, asteroids)) for station in asteroids),
        key=lambda candidate: candidate[1],
    )


def clockwise_angle(vector: Position) -> float:
    dx, dy = vector
    return atan2(dx, -dy) % tau


def distance_squared(a: Position, b: Position) -> int:
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


def vaporization_order(
    station: Position,
    asteroids: list[Position],
) -> Iterator[Position]:
    groups: dict[Position, list[Position]] = defaultdict(list)

    for asteroid in asteroids:
        if asteroid != station:
            groups[direction(station, asteroid)].append(asteroid)

    # Order directions clockwise, then asteroids by distance.
    rays: deque[deque[Position]] = deque(
        deque(
            sorted(
                groups[vector],
                key=lambda asteroid: distance_squared(station, asteroid),
            )
        )
        for vector in sorted(groups, key=clockwise_angle)
    )

    while rays:
        ray = rays.popleft()

        yield ray.popleft()

        # Keep this direction for the next rotation if necessary.
        if ray:
            rays.append(ray)


def part1(data: str) -> int:
    return best_station(parse_asteroids(data))[1]


def part2(data: str) -> int:
    asteroids = parse_asteroids(data)
    station, _ = best_station(asteroids)

    x, y = next(
        islice(
            vaporization_order(station, asteroids),
            199,
            200,
        )
    )

    return 100 * x + y


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
