from hashlib import md5
from itertools import count
from pathlib import Path


def mine(secret: str, zeros: int, start: int = 1) -> int:
    base = md5(secret.encode(), usedforsecurity=False)

    full_bytes, half_byte = divmod(zeros, 2)
    prefix = bytes(full_bytes)

    for number in count(start):
        hasher = base.copy()
        hasher.update(str(number).encode())

        digest = hasher.digest()

        if digest.startswith(prefix) and (not half_byte or digest[full_bytes] < 16):
            return number

    raise RuntimeError("No matching hash found")


def solve(data: str) -> tuple[int, int]:
    secret = data.strip()

    part1 = mine(secret, 5)

    answer1 = part1

    return answer1, mine(secret, 6, start=part1)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    answer1, answer2 = solve(data)
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")
