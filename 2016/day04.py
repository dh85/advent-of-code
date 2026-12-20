from collections import Counter
from pathlib import Path
from string import ascii_lowercase


def parse_room(line: str) -> tuple[str, int, str]:
    name, suffix = line.rsplit("-", 1)
    sector, checksum = suffix.removesuffix("]").split("[")

    return name, int(sector), checksum


def is_real(name: str, checksum: str) -> bool:
    counts = Counter(name.replace("-", ""))

    expected = "".join(sorted(counts, key=lambda c: (-counts[c], c))[:5])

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


def real_rooms(data: str) -> list[tuple[str, int]]:
    rooms = [parse_room(line) for line in data.splitlines()]

    return [
        (name, sector) for name, sector, checksum in rooms if is_real(name, checksum)
    ]


def part1(data: str) -> int:
    return sum(sector for _, sector in real_rooms(data))


def part2(data: str) -> int:
    return next(
        (
            sector
            for name, sector in real_rooms(data)
            if decrypt(name, sector) == "northpole object storage"
        )
    )


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
