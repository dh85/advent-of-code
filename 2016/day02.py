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

    position = next(
        point for point, button in keypad.items()
        if button == "5"
    )

    code: list[str] = []

    for line in instructions:
        for instruction in line:
            destination = position + DIRECTIONS[instruction]

            if destination in keypad:
                position = destination

        code.append(keypad[position])

    return "".join(code)


instructions = Path("day02.txt").read_text().splitlines()

# Part 1
print(bathroom_code(instructions, [
    "123",
    "456",
    "789",
]))

# Part 2
print(bathroom_code(instructions, [
    "  1",
    " 234",
    "56789",
    " ABC",
    "  D",
]))
