from pathlib import Path

grid = Path("day03.txt").read_text().splitlines()
height, width = len(grid), len(grid[0])

rows = [
    int(row[::-1].translate(str.maketrans(".#", "01")), 2)
    for row in grid
]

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

print(part1)
print(part2)
