import re
from collections import defaultdict
from itertools import combinations
from math import isqrt
from pathlib import Path

Particle = tuple[list[int], list[int], list[int]]


def parse_particle(line: str) -> Particle:
    values = list(map(int, re.findall(r"-?\d+", line)))
    return values[:3], values[3:6], values[6:9]


def distance_key(particle: Particle) -> tuple[int, int, int]:
    position, velocity, acceleration = particle

    quadratic = linear = constant = 0

    for p, v, a in zip(position, velocity, acceleration, strict=False):
        dominant = a or v or p
        sign = -1 if dominant < 0 else 1

        quadratic += sign * a
        linear += sign * (2 * v + a)
        constant += sign * 2 * p

    return quadratic, linear, constant


def integer_roots(a: int, b: int, c: int) -> set[int] | None:
    # Constant or linear equation.
    if a == 0:
        if b == 0:
            return None if c == 0 else set()

        if -c % b == 0:
            t = -c // b
            return {t} if t >= 0 else set()

        return set()

    # Quadratic equation.
    discriminant = b * b - 4 * a * c

    if discriminant < 0:
        return set()

    root = isqrt(discriminant)

    if root * root != discriminant:
        return set()

    denominator = 2 * a

    return {
        numerator // denominator
        for numerator in (-b + root, -b - root)
        if numerator % denominator == 0 and numerator // denominator >= 0
    }


def collision_time(first: Particle, second: Particle) -> int | None:
    times: set[int] | None = None

    for p1, v1, a1, p2, v2, a2 in zip(*first, *second, strict=False):
        dp = p1 - p2
        dv = v1 - v2
        da = a1 - a2

        roots = integer_roots(da, 2 * dv + da, 2 * dp)

        # Identical movement along this axis imposes no constraint.
        if roots is None:
            continue

        times = roots if times is None else times & roots

        if not times:
            return None

    # Identical trajectories collide immediately.
    return min(times) if times is not None else 0


def remaining_particles(particles: list[Particle]) -> int:
    events: dict[int, list[tuple[int, int]]] = defaultdict(list)

    # Calculate the earliest collision for every pair.
    for i, j in combinations(range(len(particles)), 2):
        time = collision_time(particles[i], particles[j])

        if time is not None:
            events[time].append((i, j))

    alive = set(range(len(particles)))

    # Resolve collisions in chronological order.
    for time in sorted(events):
        destroyed: set[int] = set()

        for i, j in events[time]:
            if i in alive and j in alive:
                destroyed.update((i, j))

        # All collisions at this tick happen simultaneously.
        alive.difference_update(destroyed)

    return len(alive)


def part1(data: str) -> int:
    particles = [parse_particle(line) for line in data.splitlines()]

    closest = min(
        range(len(particles)),
        key=lambda i: distance_key(particles[i]),
    )

    return closest


def part2(data: str) -> int:
    particles = [parse_particle(line) for line in data.splitlines()]

    return remaining_particles(particles)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
