import re
from collections import Counter, deque
from collections.abc import Iterator
from hashlib import md5
from itertools import count, islice
from pathlib import Path

TRIPLE = re.compile(r"(.)\1{2}")

QUINTUPLE = re.compile(r"(.)\1{4}")

WINDOW = 1000

type HashInfo = tuple[str | None, set[str]]


def hash_stream(
    salt: str,
    stretch: int = 0,
) -> Iterator[HashInfo]:
    base = md5(salt.encode(), usedforsecurity=False)

    for index in count():
        hasher = base.copy()
        hasher.update(str(index).encode())

        digest = hasher.hexdigest()

        # Additional hashing rounds for Part 2.
        for _ in range(stretch):
            digest = md5(
                digest.encode(),
                usedforsecurity=False,
            ).hexdigest()

        match = TRIPLE.search(digest)
        triple = match.group(1) if match else None

        quintuples = set(QUINTUPLE.findall(digest))

        yield triple, quintuples


def find_key(
    salt: str,
    required: int = 64,
    stretch: int = 0,
) -> int:
    stream = hash_stream(salt, stretch)

    current = next(stream)
    future: deque[HashInfo] = deque(islice(stream, WINDOW))

    counts: Counter[str] = Counter(
        char for _, quintuples in future for char in quintuples
    )

    keys = 0

    for index in count():
        triple, _ = current

        if triple is not None and counts[triple] > 0:
            keys += 1

            if keys == required:
                return index

        current = future.popleft()
        counts.subtract(current[1])

        incoming = next(stream)
        future.append(incoming)
        counts.update(incoming[1])

    raise RuntimeError("No matching key found")


def part1(data: str) -> int:
    salt = data.strip()

    return find_key(salt)


def part2(data: str) -> int:
    salt = data.strip()

    return find_key(salt, stretch=2016)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
