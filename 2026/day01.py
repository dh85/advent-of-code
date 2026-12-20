from collections import Counter
from heapq import nsmallest
from math import prod
from pathlib import Path


def solve(data: str) -> tuple[int, int]:
    counts = Counter(map(int, data.split()))

    result1 = prod(id for id, _ in counts.most_common(3))

    answer1 = result1

    result2 = prod(nsmallest(3, counts, key=counts.__getitem__))

    return answer1, result2


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    answer1, answer2 = solve(data)
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")
