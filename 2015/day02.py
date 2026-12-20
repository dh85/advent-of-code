from pathlib import Path

paper = 0
ribbon = 0

for line in Path("day02.txt").read_text().splitlines():
    a, b, c = sorted(map(int, line.split("x")))

    # Part 1: Surface area + smallest face
    paper += 3 * a * b + 2 * b * c + 2 * a * c

    # Part 2: Smallest perimeter + volume
    ribbon += 2 * (a + b) + a * b * c

print(paper)
print(ribbon)
