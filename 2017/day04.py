from pathlib import Path


def is_valid(words: list[str]) -> bool:
    return len(words) == len(set(words))


def is_valid_part2(words: list[str]) -> bool:
    return len(words) == len({"".join(sorted(word)) for word in words})


def part1(data: str) -> int:
    passphrases = [line.split() for line in data.splitlines()]

    return sum(map(is_valid, passphrases))


def part2(data: str) -> int:
    passphrases = [line.split() for line in data.splitlines()]

    return sum(map(is_valid_part2, passphrases))


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
