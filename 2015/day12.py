import json
from pathlib import Path


def sum_numbers(value: object, ignore_red: bool = False) -> int:
    match value:
        case bool():
            return 0

        case int():
            return value

        case list():
            return sum(sum_numbers(item, ignore_red) for item in value)

        case dict():
            if ignore_red and "red" in value.values():
                return 0

            return sum(sum_numbers(item, ignore_red) for item in value.values())

        case _:
            return 0


def part1(data: str) -> int:
    document = json.loads(data)

    return sum_numbers(document)


def part2(data: str) -> int:
    document = json.loads(data)

    return sum_numbers(document, ignore_red=True)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
