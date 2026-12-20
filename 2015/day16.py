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
        for key, value in (item.split(": ") for item in attributes.split(", "))
    }

    return number, properties


def matches(
    properties: dict[str, int],
    use_ranges: bool = False,
) -> bool:
    return all(
        (COMPARISONS.get(key, eq) if use_ranges else eq)(value, TARGET[key])
        for key, value in properties.items()
    )


def part1(data: str) -> int:
    sues = list(
        map(
            parse_sue,
            data.splitlines(),
        )
    )

    return next((number for number, properties in sues if matches(properties)))


def part2(data: str) -> int:
    sues = list(
        map(
            parse_sue,
            data.splitlines(),
        )
    )

    return next(
        (number for number, properties in sues if matches(properties, use_ranges=True))
    )


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
