import re
from collections import Counter
from pathlib import Path

Claim = tuple[int, int, int, int, int]


def parse_claim(line: str) -> Claim:
    claim_id, x, y, width, height = map(int, re.findall(r"\d+", line))
    return claim_id, x, y, width, height


def build_fabric(claims: list[Claim]) -> Counter[tuple[int, int]]:
    return Counter(
        (x, y)
        for _, left, top, width, height in claims
        for y in range(top, top + height)
        for x in range(left, left + width)
    )


def intact_claim(
    claims: list[Claim],
    fabric: Counter[tuple[int, int]],
) -> int:
    for claim_id, left, top, width, height in claims:
        if all(
            fabric[x, y] == 1
            for y in range(top, top + height)
            for x in range(left, left + width)
        ):
            return claim_id

    raise ValueError("No intact claim found")


claims = [
    parse_claim(line)
    for line in Path("day03.txt").read_text().splitlines()
]

fabric = build_fabric(claims)

# Part 1
print(sum(count >= 2 for count in fabric.values()))

# Part 2
print(intact_claim(claims, fabric))
