from pathlib import Path

initial = Path("day18.txt").read_text().strip()

width = len(initial)
mask = (1 << width) - 1

traps = int(initial.replace(".", "0").replace("^", "1"), 2)

safe = 0

for row in range(1, 400_001):
    safe += width - traps.bit_count()

    if row in (40, 400_000):
        print(safe)

    traps = ((traps << 1) ^ (traps >> 1)) & mask
