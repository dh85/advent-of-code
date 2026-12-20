from collections import Counter
from pathlib import Path
from string import ascii_lowercase


def parse_room(line: str) -> tuple[str, int, str]:
    name, suffix = line.rsplit("-", 1)
    sector, checksum = suffix.removesuffix("]").split("[")

    return name, int(sector), checksum


def is_real(name: str, checksum: str) -> bool:
    counts = Counter(name.replace("-", ""))

    expected = "".join(
        sorted(counts, key=lambda c: (-counts[c], c))[:5]
    )

    return expected == checksum


def decrypt(name: str, sector: int) -> str:
    shift = sector % 26
    alphabet = ascii_lowercase
    rotated = alphabet[shift:] + alphabet[:shift]

    translation = str.maketrans(
        alphabet + "-",
        rotated + " ",
    )

    return name.translate(translation)


rooms = [
    parse_room(line)
    for line in Path("day04.txt").read_text().splitlines()
]

real_rooms = [
    (name, sector)
    for name, sector, checksum in rooms
    if is_real(name, checksum)
]

# Part 1
print(sum(sector for _, sector in real_rooms))

# Part 2
print(next(
    sector
    for name, sector in real_rooms
    if decrypt(name, sector) == "northpole object storage"
))
