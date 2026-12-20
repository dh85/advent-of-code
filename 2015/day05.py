from itertools import pairwise
from pathlib import Path

VOWELS = frozenset("aeiou")
FORBIDDEN = ("ab", "cd", "pq", "xy")


def is_nice_v1(text: str) -> bool:
    return (
        not any(pair in text for pair in FORBIDDEN)
        and sum(c in VOWELS for c in text) >= 3
        and any(a == b for a, b in pairwise(text))
    )


def has_repeated_pair(text: str) -> bool:
    first_seen: dict[str, int] = {}

    for i in range(len(text) - 1):
        pair = text[i:i + 2]

        if i - first_seen.setdefault(pair, i) >= 2:
            return True

    return False


def is_nice_v2(text: str) -> bool:
    return (
        any(text[i] == text[i + 2] for i in range(len(text) - 2))
        and has_repeated_pair(text)
    )


strings = Path("day05.txt").read_text().splitlines()

# Part 1
print(sum(map(is_nice_v1, strings)))

# Part 2
print(sum(map(is_nice_v2, strings)))
