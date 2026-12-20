from itertools import groupby
from pathlib import Path


def look_and_say(sequence: str) -> str:
    return "".join(
        f"{len(list(group))}{digit}"
        for digit, group in groupby(sequence)
    )


sequence = Path("day10.txt").read_text().strip()

for step in range(1, 51):
    sequence = look_and_say(sequence)

    if step in (40, 50):
        print(len(sequence))
