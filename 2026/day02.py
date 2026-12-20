from pathlib import Path

COLOURS = {colour: i for i, colour in enumerate("roygbv")}


def distance(program: str) -> int:
    return sum(
        (COLOURS[b] - COLOURS[a]) % 6 or 6
        for a, b in zip("r" + program, program)
    )


program = Path("day02.txt").read_text().strip()

# Part 1
print(distance(program))

# Part 2
offset = max(
    ((-COLOURS[colour]) % 6 for colour in set(program)),
    default=0,
)

print(6 * len(program) - offset)
