from operator import eq, gt, lt
from pathlib import Path

TARGET = {
    "children": 3,
    "cats": 7,
    "samoyeds": 2,
    "pomeranians": 3,
    "akitas": 0,
    "vizslas": 0,
    "goldfish": 5,
    "trees": 3,
    "cars": 2,
    "perfumes": 1,
}

COMPARISONS = {
    "cats": gt,
    "trees": gt,
    "pomeranians": lt,
    "goldfish": lt,
}


def parse_sue(line: str) -> tuple[int, dict[str, int]]:
    name, attributes = line.split(": ", 1)

    number = int(name.split()[1])

    properties = {
        key: int(value)
        for key, value in (
            item.split(": ")
            for item in attributes.split(", ")
        )
    }

    return number, properties


def matches(
    properties: dict[str, int],
    use_ranges: bool = False,
) -> bool:
    return all(
        (COMPARISONS.get(key, eq) if use_ranges else eq)(
            value, TARGET[key]
        )
        for key, value in properties.items()
    )


sues = list(map(
    parse_sue,
    Path("day16.txt").read_text().splitlines(),
))

# Part 1
print(next(
    number
    for number, properties in sues
    if matches(properties)
))

# Part 2
print(next(
    number
    for number, properties in sues
    if matches(properties, use_ranges=True)
))
