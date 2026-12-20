from itertools import pairwise, permutations
from math import inf
from pathlib import Path


def solve(data: str) -> tuple[float, int]:
    distances: dict[tuple[str, str], int] = {}

    locations: set[str] = set()

    for line in data.splitlines():
        a, _, b, _, distance = line.split()

        distances[a, b] = int(distance)
        distances[b, a] = int(distance)

        locations.update((a, b))

    shortest = inf

    longest = 0

    for route in permutations(locations):
        if route[0] > route[-1]:
            continue

        distance = sum(distances[a, b] for a, b in pairwise(route))

        shortest = min(shortest, distance)
        longest = max(longest, distance)

    answer1 = shortest

    return answer1, longest


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    answer1, answer2 = solve(data)
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")
