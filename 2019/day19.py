from pathlib import Path

if __package__:
    from .intcode import parse_program, run_intcode
else:
    from intcode import parse_program, run_intcode


def beam_at(program: list[int], x: int, y: int) -> bool:
    _, outputs = run_intcode(program, [x, y])
    return outputs[0] == 1


def scan_area(program: list[int], size: int = 50) -> list[str]:
    return [
        "".join("#" if beam_at(program, x, y) else "." for x in range(size))
        for y in range(size)
    ]


def find_square(
    program: list[int],
    size: int = 100,
) -> tuple[int, int]:
    x = 0
    y = size - 1

    while True:
        # Locate the left edge of the beam on this row.
        while not beam_at(program, x, y):
            x += 1

        # Calculate the opposite corner of the square.
        top = y - size + 1
        right = x + size - 1

        if beam_at(program, right, top):
            return x, top

        y += 1


def part1(data: str) -> int:
    program = parse_program(data)

    area = scan_area(program)

    return sum(row.count("#") for row in area)


def part2(data: str, *, verbose: bool = False) -> int:
    program = parse_program(data)

    x, y = find_square(program)

    if verbose:
        print(f"Square position: {x},{y}")

    return x * 10_000 + y


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data, verbose=True)}")
