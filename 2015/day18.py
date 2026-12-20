from pathlib import Path


def animate(
    rows: list[int],
    width: int,
    steps: int,
    stuck_corners: bool = False,
) -> list[int]:
    rows = rows.copy()

    mask = (1 << width) - 1
    corners = 1 | (1 << (width - 1))

    if stuck_corners:
        rows[0] |= corners
        rows[-1] |= corners

    for _ in range(steps):
        padded = [0, *rows, 0]
        next_rows: list[int] = []

        for y in range(1, len(padded) - 1):
            above, current, below = padded[y - 1 : y + 2]

            neighbours = (
                above << 1,
                above,
                above >> 1,
                current << 1,
                current >> 1,
                below << 1,
                below,
                below >> 1,
            )

            ones = twos = fours = 0

            for neighbour in neighbours:
                carry = ones & neighbour
                ones ^= neighbour

                carry2 = twos & carry
                twos ^= carry

                fours ^= carry2

            next_row = twos & ~fours & (ones | current) & mask
            next_rows.append(next_row)

        if stuck_corners:
            next_rows[0] |= corners
            next_rows[-1] |= corners

        rows = next_rows

    return rows


def part1(data: str) -> int:
    grid = data.splitlines()

    width = len(grid[0])

    rows = [int(row.replace(".", "0").replace("#", "1"), 2) for row in grid]

    return sum(row.bit_count() for row in animate(rows, width, 100))


def part2(data: str) -> int:
    grid = data.splitlines()

    width = len(grid[0])

    rows = [int(row.replace(".", "0").replace("#", "1"), 2) for row in grid]

    return sum(row.bit_count() for row in animate(rows, width, 100, stuck_corners=True))


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
