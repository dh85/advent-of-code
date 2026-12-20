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


def part1(data: str) -> int:
    parents = parse_orbits(data)

    depths = orbit_depths(parents)

    return sum(depths.values())


def part2(data: str) -> int:
    parents = parse_orbits(data)

    return orbital_transfers(parents)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
