from collections import defaultdict
from itertools import pairwise, permutations
from pathlib import Path


def optimal_happiness(
    guests: set[str],
    happiness: dict[tuple[str, str], int],
) -> int:
    first = min(guests)

    return max(
        sum(
            happiness[a, b]
            for a, b in pairwise((first, *others, first))
        )
        for others in permutations(guests - {first})
        if others[0] < others[-1]
    )


guests: set[str] = set()
happiness: dict[tuple[str, str], int] = defaultdict(int)

for line in Path("day13.txt").read_text().splitlines():
    parts = line.rstrip(".").split()

    person = parts[0]
    neighbour = parts[-1]
    amount = int(parts[3])

    if parts[2] == "lose":
        amount = -amount

    guests.update((person, neighbour))

    happiness[person, neighbour] += amount
    happiness[neighbour, person] += amount

# Part 1
print(optimal_happiness(guests, happiness))

# Part 2
guests.add("Me")
print(optimal_happiness(guests, happiness))
