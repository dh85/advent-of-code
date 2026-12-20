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


players, last_marble = map(
    int,
    re.findall(r"\d+", Path("day09.txt").read_text()),
)

# Part 1
print(high_score(players, last_marble))

# Part 2
print(high_score(players, last_marble * 100))
