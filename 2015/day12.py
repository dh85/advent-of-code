import json
from pathlib import Path


def sum_numbers(value: object, ignore_red: bool = False) -> int:
    match value:
        case bool():
            return 0

        case int():
            return value

        case list():
            return sum(
                sum_numbers(item, ignore_red)
                for item in value
            )

        case dict():
            if ignore_red and "red" in value.values():
                return 0

            return sum(
                sum_numbers(item, ignore_red)
                for item in value.values()
            )

        case _:
            return 0


document = json.loads(Path("day12.txt").read_text())

# Part 1
print(sum_numbers(document))

# Part 2
print(sum_numbers(document, ignore_red=True))
