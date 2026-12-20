from pathlib import Path


def escape(offsets: list[int], part2: bool = False) -> int:
    offsets = offsets.copy()
    position = 0
    steps = 0
    size = len(offsets)

    while 0 <= position < size:
        jump = offsets[position]
        offsets[position] += -1 if part2 and jump >= 3 else 1
        position += jump
        steps += 1

    return steps


offsets = list(map(int, Path("day05.txt").read_text().split()))

# Part 1
print(escape(offsets))

# Part 2
print(escape(offsets, part2=True))
