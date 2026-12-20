from pathlib import Path


def solve(data: str) -> tuple[int, int]:
    grid = data.splitlines()

    height, width = len(grid), len(grid[0])

    rows = [int(row[::-1].translate(str.maketrans(".#", "01")), 2) for row in grid]

    part1 = 0

    part2 = 0

    for span in range(1, min(height, width)):
        for a in range(1, span + 1):
            b = span - a
            count = 0

            for y in range(height - span):
                corners = (
                    (rows[y] >> b)
                    & (rows[y + b] >> span)
                    & (rows[y + span] >> a)
                    & rows[y + a]
                )
                count += corners.bit_count()

            if b == 0:
                part1 += count

            part2 += count

    return part1, part2


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    answer1, answer2 = solve(data)
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")
