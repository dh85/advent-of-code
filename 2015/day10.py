from itertools import groupby
from pathlib import Path


def look_and_say(sequence: str) -> str:
    return "".join(f"{len(list(group))}{digit}" for digit, group in groupby(sequence))


def solve(data: str) -> tuple[int, int]:
    sequence = data.strip()
    answer1 = 0
    for step in range(1, 51):
        sequence = look_and_say(sequence)
        if step == 40:
            answer1 = len(sequence)
    return answer1, len(sequence)


if __name__ == "__main__":
    answer1, answer2 = solve(Path(__file__).with_suffix(".txt").read_text())
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")
