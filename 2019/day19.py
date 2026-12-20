from pathlib import Path

from intcode import run_intcode


def beam_at(program: list[int], x: int, y: int) -> bool:
    _, outputs = run_intcode(program, [x, y])
    return outputs[0] == 1


def scan_area(program: list[int], size: int = 50) -> list[str]:
    return [
        "".join(
            "#" if beam_at(program, x, y) else "."
            for x in range(size)
        )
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


program = [
    int(value)
    for value in Path("day19.txt").read_text().strip().split(",")
]

area = scan_area(program)
print(f"Part 1: {sum(row.count('#') for row in area)}")

x, y = find_square(program)

print(f"Square position: {x},{y}")
print(f"Part 2: {x * 10_000 + y}")
