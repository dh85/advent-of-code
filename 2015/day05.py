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
        pair = text[i : i + 2]

        if i - first_seen.setdefault(pair, i) >= 2:
            return True

    return False


def is_nice_v2(text: str) -> bool:
    return any(
        text[i] == text[i + 2] for i in range(len(text) - 2)
    ) and has_repeated_pair(text)


def part1(data: str) -> int:
    strings = data.splitlines()

    return sum(map(is_nice_v1, strings))


def part2(data: str) -> int:
    strings = data.splitlines()

    return sum(map(is_nice_v2, strings))


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
