from pathlib import Path

DIRECTIONS = {
    "U": -1j,
    "D": 1j,
    "L": -1,
    "R": 1,
}


def bathroom_code(
    instructions: list[str],
    layout: list[str],
) -> str:
    keypad = {
        complex(x, y): button
        for y, row in enumerate(layout)
        for x, button in enumerate(row)
        if button != " "
    }

    position = next(point for point, button in keypad.items() if button == "5")

    code: list[str] = []

    for line in instructions:
        for instruction in line:
            destination = position + DIRECTIONS[instruction]

            if destination in keypad:
                position = destination

        code.append(keypad[position])

    return "".join(code)


def part1(data: str) -> str:
    instructions = data.splitlines()

    return bathroom_code(instructions, ["123", "456", "789"])


def part2(data: str) -> str:
    instructions = data.splitlines()

    return bathroom_code(instructions, ["  1", " 234", "56789", " ABC", "  D"])


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
