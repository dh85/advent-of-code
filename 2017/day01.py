from pathlib import Path


def captcha(digits: str, offset: int = 1) -> int:
    offset %= len(digits)
    rotated = digits[offset:] + digits[:offset]

    return sum(
        int(a)
        for a, b in zip(digits, rotated, strict=True)
        if a == b
    )


digits = Path("day01.txt").read_text().strip()

# Part 1
print(captcha(digits))

# Part 2
print(captcha(digits, len(digits) // 2))
