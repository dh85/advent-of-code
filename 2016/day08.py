from pathlib import Path


def rotate(value: int, shift: int, width: int) -> int:
    shift %= width
    mask = (1 << width) - 1

    return ((value << shift) | (value >> (width - shift))) & mask


def run_display(
    instructions: list[str],
    width: int = 50,
    height: int = 6,
) -> list[int]:
    rows = [0] * height

    for instruction in instructions:
        match instruction.split():
            case ["rect", dimensions]:
                a, b = map(int, dimensions.split("x"))
                mask = (1 << a) - 1

                for y in range(b):
                    rows[y] |= mask

            case ["rotate", "row", row, "by", amount]:
                y = int(row[2:])
                rows[y] = rotate(rows[y], int(amount), width)

            case ["rotate", "column", column, "by", amount]:
                x = int(column[2:])
                mask = 1 << x

                # Extract the column into a separate bitmask.
                bits = sum(((row >> x) & 1) << y for y, row in enumerate(rows))

                bits = rotate(bits, int(amount), height)

                # Write the rotated column back.
                for y in range(height):
                    rows[y] = (rows[y] & ~mask) | (((bits >> y) & 1) << x)

            case _:
                raise ValueError(f"Invalid instruction: {instruction}")

    return rows


def render_display(rows: list[int], width: int = 50) -> str:
    return "\n".join(
        "".join("█" if row & (1 << x) else " " for x in range(width)) for row in rows
    )


def solve(data: str) -> tuple[int, str]:
    instructions = data.splitlines()

    screen = run_display(instructions)

    answer1 = sum(row.bit_count() for row in screen)

    return answer1, render_display(screen)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    answer1, answer2 = solve(data)
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")
