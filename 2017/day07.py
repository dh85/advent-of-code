from collections import Counter
from functools import cache
from pathlib import Path

weights: dict[str, int] = {}
children: dict[str, list[str]] = {}

for line in Path("day07.txt").read_text().splitlines():
    parent, _, supported = line.partition(" -> ")
    name, weight = parent.split()

    weights[name] = int(weight.strip("()"))
    children[name] = supported.split(", ") if supported else []


@cache
def total_weight(name: str) -> int:
    return weights[name] + sum(
        total_weight(child) for child in children[name]
    )


def find_correction(name: str) -> int | None:
    # Check deeper sub-towers first.
    for child in children[name]:
        correction = find_correction(child)
        if correction is not None:
            return correction

    totals = {
        child: total_weight(child)
        for child in children[name]
    }

    counts = Counter(totals.values())

    if len(counts) <= 1:
        return None

    # Identify the expected and incorrect weights.
    (expected, frequency), (incorrect, occurrences) = counts.most_common(2)

    if len(counts) != 2 or frequency < 2 or occurrences != 1:
        raise ValueError("Ambiguous weight imbalance")

    wrong = next(
        child for child, weight in totals.items()
        if weight == incorrect
    )

    return weights[wrong] + expected - incorrect


# Part 1
supported_programs = {
    child
    for programs in children.values()
    for child in programs
}

root = next(iter(weights.keys() - supported_programs))
print(root)

# Part 2
print(find_correction(root))
