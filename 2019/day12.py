import re
from itertools import combinations
from math import lcm
from pathlib import Path

type Position = tuple[int, int, int]


def parse_moons(data: str) -> list[Position]:
    moons: list[Position] = []

    for line in data.strip().splitlines():
        x, y, z = map(int, re.findall(r"-?\d+", line))
        moons.append((x, y, z))

    return moons


def step_axis(positions: list[int], velocities: list[int]) -> None:
    # Apply gravity to every unique pair of moons.
    for i, j in combinations(range(len(positions)), 2):
        delta = (
            (positions[i] < positions[j])
            - (positions[i] > positions[j])
        )

        velocities[i] += delta
        velocities[j] -= delta

    # Apply velocity only after all gravity calculations.
    for i, velocity in enumerate(velocities):
        positions[i] += velocity


def total_energy(initial: list[Position], steps: int) -> int:
    positions = [
        list(axis)
        for axis in zip(*initial, strict=True)
    ]

    velocities = [
        [0] * len(initial)
        for _ in positions
    ]

    for _ in range(steps):
        for pos, vel in zip(positions, velocities, strict=True):
            step_axis(pos, vel)

    return sum(
        sum(abs(axis[i]) for axis in positions)
        * sum(abs(axis[i]) for axis in velocities)
        for i in range(len(initial))
    )

def axis_period(initial: list[int]) -> int:
    positions = initial.copy()
    velocities = [0] * len(initial)

    steps = 0

    while True:
        step_axis(positions, velocities)
        steps += 1

        if positions == initial and not any(velocities):
            return steps


def system_period(moons: list[Position]) -> int:
    periods = [
        axis_period(list(axis))
        for axis in zip(*moons, strict=True)
    ]

    return lcm(*periods)


moons = parse_moons(Path("day12.txt").read_text())

# Part 1
print(total_energy(moons, 1000))

# Part 2
print(system_period(moons))
