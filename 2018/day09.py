import re
from collections import deque
from pathlib import Path


def high_score(players: int, last_marble: int) -> int:
    circle = deque([0])
    scores = [0] * players

    for marble in range(1, last_marble + 1):
        if marble % 23 == 0:
            circle.rotate(7)
            removed = circle.pop()

            scores[(marble - 1) % players] += marble + removed

            circle.rotate(-1)
        else:
            circle.rotate(-1)
            circle.append(marble)

    return max(scores)


def part1(data: str) -> int:
    players, last_marble = map(
        int,
        re.findall(r"\d+", data),
    )

    return high_score(players, last_marble)


def part2(data: str) -> int:
    players, last_marble = map(
        int,
        re.findall(r"\d+", data),
    )

    return high_score(players, last_marble * 100)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
