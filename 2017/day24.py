from collections import defaultdict
from functools import cache
from pathlib import Path

Component = tuple[int, int]


def build_bridges(components: list[Component]) -> tuple[int, int]:
    connections: dict[int, list[tuple[int, int]]] = defaultdict(list)

    for index, (a, b) in enumerate(components):
        connections[a].append((index, b))

        if a != b:
            connections[b].append((index, a))

    @cache
    def search(port: int, used: int) -> tuple[int, int, int]:
        strongest = 0
        longest = (0, 0)

        for index, other in connections[port]:
            bit = 1 << index

            if used & bit:
                continue

            strength = port + other

            child_strength, child_length, child_longest_strength = search(
                other, used | bit
            )

            # Part 1: maximise strength.
            strongest = max(strongest, strength + child_strength)

            # Part 2: maximise length, then strength.
            longest = max(
                longest,
                (child_length + 1, strength + child_longest_strength),
            )

        return strongest, longest[0], longest[1]

    strongest, _, longest_strength = search(0, 0)

    return strongest, longest_strength


components: list[Component] = []

for line in Path("day24.txt").read_text().splitlines():
    a, b = map(int, line.split("/"))
    components.append((a, b))

part1, part2 = build_bridges(components)

print(part1)
print(part2)
