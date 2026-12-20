from pathlib import Path


def captcha(digits: str, offset: int = 1) -> int:
    offset %= len(digits)
    rotated = digits[offset:] + digits[:offset]

    return sum(int(a) for a, b in zip(digits, rotated, strict=True) if a == b)


def part1(data: str) -> int:
    digits = data.strip()

    return captcha(digits)


def part2(data: str) -> int:
    digits = data.strip()

    return captcha(digits, len(digits) // 2)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
