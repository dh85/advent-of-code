from pathlib import Path

COLOURS = {colour: i for i, colour in enumerate("roygbv")}


def distance(program: str) -> int:
    return sum(
        (COLOURS[b] - COLOURS[a]) % 6 or 6
        for a, b in zip("r" + program, program, strict=False)
    )


def part1(data: str) -> int:
    program = data.strip()

    return distance(program)


def part2(data: str) -> int:
    program = data.strip()

    offset = max(
        ((-COLOURS[colour]) % 6 for colour in set(program)),
        default=0,
    )

    return 6 * len(program) - offset


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
