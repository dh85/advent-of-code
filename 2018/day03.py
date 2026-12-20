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


def solve(data: str) -> tuple[int, int]:
    claims = [parse_claim(line) for line in data.splitlines()]

    fabric = build_fabric(claims)

    answer1 = sum(count >= 2 for count in fabric.values())

    return answer1, intact_claim(claims, fabric)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    answer1, answer2 = solve(data)
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")
