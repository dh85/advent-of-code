import re
from pathlib import Path
from string import ascii_lowercase

FORBIDDEN = frozenset("iol")
PAIRS = re.compile(r"(.)\1")

STRAIGHTS = tuple(
    ascii_lowercase[i : i + 3]
    for i in range(24)
    if not FORBIDDEN.intersection(ascii_lowercase[i : i + 3])
)


def increment(password: str) -> str:
    letters = list(password)

    # Increment as a base-26 number.
    for i in range(len(letters) - 1, -1, -1):
        if letters[i] == "z":
            letters[i] = "a"
        else:
            letters[i] = chr(ord(letters[i]) + 1)
            break

    # Skip ranges containing forbidden letters.
    for i, letter in enumerate(letters):
        if letter in FORBIDDEN:
            letters[i] = chr(ord(letter) + 1)
            letters[i + 1 :] = ["a"] * (len(letters) - i - 1)
            break

    return "".join(letters)


def is_valid(password: str) -> bool:
    return (
        not FORBIDDEN.intersection(password)
        and any(straight in password for straight in STRAIGHTS)
        and len(set(PAIRS.findall(password))) >= 2
    )


def next_password(password: str) -> str:
    while True:
        password = increment(password)

        if is_valid(password):
            return password


def solve(data: str) -> tuple[str, str]:
    password = data.strip()
    first = next_password(password)
    return first, next_password(first)


if __name__ == "__main__":
    answer1, answer2 = solve(Path(__file__).with_suffix(".txt").read_text())
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")
