from collections import defaultdict
from itertools import pairwise, permutations
from pathlib import Path


def optimal_happiness(
    guests: set[str],
    happiness: dict[tuple[str, str], int],
) -> int:
    first = min(guests)

    return max(
        sum(happiness[a, b] for a, b in pairwise((first, *others, first)))
        for others in permutations(guests - {first})
        if others[0] < others[-1]
    )


def parse_happiness(data: str) -> tuple[set[str], dict[tuple[str, str], int]]:
    guests: set[str] = set()

    happiness: dict[tuple[str, str], int] = defaultdict(int)

    for line in data.splitlines():
        parts = line.rstrip(".").split()

        person = parts[0]
        neighbour = parts[-1]
        amount = int(parts[3])

        if parts[2] == "lose":
            amount = -amount

        guests.update((person, neighbour))

        happiness[person, neighbour] += amount
        happiness[neighbour, person] += amount

    return guests, happiness


def part1(data: str) -> int:
    guests, happiness = parse_happiness(data)

    return optimal_happiness(guests, happiness)


def part2(data: str) -> int:
    guests, happiness = parse_happiness(data)

    guests.add("Me")

    return optimal_happiness(guests, happiness)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
