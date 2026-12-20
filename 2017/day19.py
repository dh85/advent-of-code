from pathlib import Path


def follow_path(diagram: str) -> tuple[str, int]:
    grid = {
        (x, y): char
        for y, row in enumerate(diagram.splitlines())
        for x, char in enumerate(row)
        if char != " "
    }

    x, y = next(
        (x, y)
        for (x, y), char in grid.items()
        if y == 0 and char == "|"
    )

    dx, dy = 0, 1
    letters: list[str] = []
    steps = 0

    while (x, y) in grid:
        steps += 1
        char = grid[x, y]

        if char.isalpha():
            letters.append(char)

        elif char == "+":
            for nx, ny in ((-dy, dx), (dy, -dx)):
                if (x + nx, y + ny) in grid:
                    dx, dy = nx, ny
                    break
            else:
                raise ValueError(f"No valid turn at {(x, y)}")

        x += dx
        y += dy

    return "".join(letters), steps


diagram = Path("day19.txt").read_text()

part1, part2 = follow_path(diagram)

print(part1)
print(part2)
