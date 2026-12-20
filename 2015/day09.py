from itertools import pairwise, permutations
from math import inf
from pathlib import Path

distances: dict[tuple[str, str], int] = {}
locations: set[str] = set()

for line in Path("day09.txt").read_text().splitlines():
    a, _, b, _, distance = line.split()

    distances[a, b] = int(distance)
    distances[b, a] = int(distance)

    locations.update((a, b))

shortest = inf
longest = 0

for route in permutations(locations):
    if route[0] > route[-1]:
        continue

    distance = sum(
        distances[a, b]
        for a, b in pairwise(route)
    )

    shortest = min(shortest, distance)
    longest = max(longest, distance)

# Part 1
print(shortest)

# Part 2
print(longest)
