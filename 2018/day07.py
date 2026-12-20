from collections import defaultdict
from heapq import heapify, heappop, heappush
from pathlib import Path

Dependencies = dict[str, set[str]]


def parse_dependencies(data: str) -> Dependencies:
    prerequisites: Dependencies = defaultdict(set)

    for line in data.splitlines():
        parts = line.split()
        first, second = parts[1], parts[7]

        prerequisites.setdefault(first, set())
        prerequisites[second].add(first)

    return prerequisites


def schedule(
    prerequisites: Dependencies,
    workers: int = 1,
    base_time: int = 0,
) -> tuple[str, int]:
    dependents: Dependencies = defaultdict(set)

    for step, requirements in prerequisites.items():
        for requirement in requirements:
            dependents[requirement].add(step)

    remaining = {
        step: len(requirements)
        for step, requirements in prerequisites.items()
    }

    ready = [step for step, count in remaining.items() if count == 0]
    heapify(ready)

    active: list[tuple[int, str]] = []
    order: list[str] = []
    elapsed = 0

    while ready or active:
        # Assign available steps to idle workers.
        while ready and len(active) < workers:
            step = heappop(ready)
            duration = base_time + ord(step) - ord("A") + 1

            heappush(active, (elapsed + duration, step))

        # Advance directly to the next completion time.
        elapsed = active[0][0]

        # Process every step completing at this time.
        while active and active[0][0] == elapsed:
            _, step = heappop(active)
            order.append(step)

            for dependent in dependents[step]:
                remaining[dependent] -= 1

                if remaining[dependent] == 0:
                    heappush(ready, dependent)

    if len(order) != len(prerequisites):
        raise ValueError("Circular dependency detected")

    return "".join(order), elapsed


prerequisites = parse_dependencies(Path("day07.txt").read_text())

# Part 1
order, _ = schedule(prerequisites)
print(order)

# Part 2
_, elapsed = schedule(prerequisites, workers=5, base_time=60)
print(elapsed)
