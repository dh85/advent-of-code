import re
from heapq import heappop, heappush
from itertools import combinations
from pathlib import Path

TOP = 3

type Pair = tuple[int, int]
type State = tuple[int, tuple[Pair, ...]]


def parse_floors(lines: list[str]) -> tuple[Pair, ...]:
    elements: dict[str, list[int]] = {}

    for floor, line in enumerate(lines):
        for element, kind in re.findall(
            r"(\w+)(?:-compatible)? (generator|microchip)",
            line,
        ):
            positions = elements.setdefault(element, [-1, -1])
            positions[0 if kind == "generator" else 1] = floor

    return tuple(sorted(
        (generator, microchip)
        for generator, microchip in elements.values()
    ))


def is_safe(pairs: tuple[Pair, ...]) -> bool:
    generators = {generator for generator, _ in pairs}

    return all(
        generator == microchip or microchip not in generators
        for generator, microchip in pairs
    )


def heuristic(elevator: int, pairs: tuple[Pair, ...]) -> int:
    estimate = 0

    for boundary in range(TOP):
        items = sum(
            (generator <= boundary) + (microchip <= boundary)
            for generator, microchip in pairs
        )

        if items == 0:
            continue

        if elevator <= boundary:
            estimate += 2 * max(1, items - 1) - 1
        else:
            estimate += 2 * items

    return estimate


def minimum_steps(pairs: tuple[Pair, ...]) -> int:
    start: State = (0, tuple(sorted(pairs)))

    queue: list[tuple[int, int, State]] = [
        (heuristic(*start), 0, start)
    ]

    best: dict[State, int] = {start: 0}

    while queue:
        _, negative_steps, state = heappop(queue)
        steps = -negative_steps

        if steps != best[state]:
            continue

        elevator, pairs = state

        if all(g == m == TOP for g, m in pairs):
            return steps

        # Identify items currently on the elevator's floor.
        items = [
            (i, kind)
            for i, pair in enumerate(pairs)
            for kind, floor in enumerate(pair)
            if floor == elevator
        ]

        for destination in (elevator + 1, elevator - 1):
            if not 0 <= destination <= TOP:
                continue

            # Carry either one or two items.
            for amount in (1, 2):
                for cargo in combinations(items, amount):
                    moved = list(pairs)

                    for i, kind in cargo:
                        g, m = moved[i]

                        moved[i] = (
                            (destination, m)
                            if kind == 0
                            else (g, destination)
                        )

                    canonical = tuple(sorted(moved))

                    if not is_safe(canonical):
                        continue

                    next_state: State = (destination, canonical)
                    next_steps = steps + 1

                    if (
                        next_state in best
                        and best[next_state] <= next_steps
                    ):
                        continue

                    best[next_state] = next_steps

                    priority = (
                        next_steps
                        + heuristic(destination, canonical)
                    )

                    heappush(
                        queue,
                        (priority, -next_steps, next_state),
                    )

    raise ValueError("No valid elevator route found")


pairs = parse_floors(
    Path("day11.txt").read_text().splitlines()
)

# Part 1
print(minimum_steps(pairs))

# Part 2
print(minimum_steps((*pairs, (0, 0), (0, 0))))
