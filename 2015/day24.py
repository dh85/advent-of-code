from collections.abc import Iterator
from functools import cache
from itertools import combinations
from math import prod
from pathlib import Path


def ideal_entanglement(weights: list[int], groups: int) -> int:
    weights = sorted(weights, reverse=True)

    target, remainder = divmod(sum(weights), groups)

    if remainder:
        raise ValueError("Packages cannot be divided equally")

    count = len(weights)
    full_mask = (1 << count) - 1

    def subset_masks(
        available: int,
        required: int,
    ) -> Iterator[int]:
        if required == 0:
            yield 0
            return

        if required < 0:
            return

        while available:
            bit = available & -available
            available ^= bit

            weight = weights[bit.bit_length() - 1]

            if weight <= required:
                for tail in subset_masks(available, required - weight):
                    yield bit | tail

    @cache
    def can_partition(available: int, groups_left: int) -> bool:
        # The final group must already have the correct weight.
        if groups_left == 1:
            return True

        # Two groups remain: use bitset subset-sum DP.
        if groups_left == 2:
            reachable = 1
            goal = 1 << target

            for i, weight in enumerate(weights):
                if available & (1 << i):
                    reachable |= reachable << weight

                    if reachable & goal:
                        return True

            return False

        # Fix one package in the next group to eliminate
        # equivalent permutations of the remaining groups.
        anchor = available & -available
        weight = weights[anchor.bit_length() - 1]

        for subset in subset_masks(
            available ^ anchor,
            target - weight,
        ):
            group = anchor | subset

            if can_partition(
                available ^ group,
                groups_left - 1,
            ):
                return True

        return False

    # Try increasing numbers of packages in the first group.
    for size in range(1, count + 1):
        candidates: list[tuple[int, int]] = []

        for indices in combinations(range(count), size):
            selected = tuple(weights[i] for i in indices)

            if sum(selected) != target:
                continue

            quantum_entanglement = prod(selected)
            mask = sum(1 << i for i in indices)

            candidates.append((quantum_entanglement, mask))

        # Try the smallest quantum entanglement first.
        for entanglement, mask in sorted(candidates):
            if can_partition(full_mask ^ mask, groups - 1):
                return entanglement

    raise ValueError("No valid package arrangement found")


def part1(data: str) -> int:
    weights = list(
        map(
            int,
            data.splitlines(),
        )
    )

    return ideal_entanglement(weights, groups=3)


def part2(data: str) -> int:
    weights = list(
        map(
            int,
            data.splitlines(),
        )
    )

    return ideal_entanglement(weights, groups=4)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
