from collections import defaultdict, deque
from pathlib import Path


def parse_orbits(data: str) -> dict[str, str]:
    parents: dict[str, str] = {}

    for line in data.strip().splitlines():
        parent, child = line.split(")")
        parents[child] = parent

    return parents


def orbit_depths(parents: dict[str, str]) -> dict[str, int]:
    children: dict[str, list[str]] = defaultdict(list)

    for child, parent in parents.items():
        children[parent].append(child)

    depths = {"COM": 0}
    queue = deque(["COM"])

    while queue:
        parent = queue.popleft()

        for child in children[parent]:
            depths[child] = depths[parent] + 1
            queue.append(child)

    return depths

def orbital_transfers(parents: dict[str, str]) -> int:
    current = parents["YOU"]
    steps = 0

    ancestors: dict[str, int] = {}

    # Record distances from YOU's orbit to every ancestor.
    while True:
        ancestors[current] = steps

        if current == "COM":
            break

        current = parents[current]
        steps += 1

    # Follow SAN's ancestors until a common ancestor is found.
    current = parents["SAN"]
    steps = 0

    while current not in ancestors:
        current = parents[current]
        steps += 1

    return ancestors[current] + steps


parents = parse_orbits(Path("day06.txt").read_text())

# Part 1
depths = orbit_depths(parents)
print(sum(depths.values()))

# Part 2
print(orbital_transfers(parents))
