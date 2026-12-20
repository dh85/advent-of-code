from collections import Counter
from pathlib import Path

messages = Path("day06.txt").read_text().splitlines()

part1: list[str] = []
part2: list[str] = []

for column in zip(*messages, strict=True):
    counts = Counter(column)

    part1.append(max(counts, key=counts.__getitem__))
    part2.append(min(counts, key=counts.__getitem__))

print("".join(part1))
print("".join(part2))
