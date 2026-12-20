from pathlib import Path


def part1(data: str) -> int:
    return data.count("(") - data.count(")")


def part2(data: str) -> int:
    floor = 0

    for position, instruction in enumerate(data.strip(), start=1):
        floor += 1 if instruction == "(" else -1

        if floor == -1:
            return position

    raise ValueError("Basement was never reached")


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text().strip()

    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
