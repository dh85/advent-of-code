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

        if digest.startswith(prefix) and (
            not half_byte or digest[full_bytes] < 16
        ):
            return number

    raise RuntimeError("No matching hash found")


secret = Path("day04.txt").read_text().strip()

# Part 1
part1 = mine(secret, 5)
print(part1)

# Part 2
print(mine(secret, 6, start=part1))
