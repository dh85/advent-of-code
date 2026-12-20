from collections.abc import Iterator
from pathlib import Path


def parse_node(numbers: Iterator[int]) -> tuple[int, int]:
    child_count = next(numbers)
    metadata_count = next(numbers)

    total = 0
    child_values: list[int] = []

    for _ in range(child_count):
        child_total, child_value = parse_node(numbers)
        total += child_total
        child_values.append(child_value)

    metadata = [next(numbers) for _ in range(metadata_count)]
    total += sum(metadata)

    if child_count == 0:
        value = sum(metadata)
    else:
        value = sum(child_values[i - 1] for i in metadata if 1 <= i <= child_count)

    return total, value


def solve(data: str) -> tuple[int, int]:
    numbers = map(int, data.split())

    part1, part2 = parse_node(numbers)

    return part1, part2


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    answer1, answer2 = solve(data)
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")
