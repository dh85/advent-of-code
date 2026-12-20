from collections import Counter
from heapq import nsmallest
from math import prod
from pathlib import Path

counts = Counter(map(int, Path("day01.txt").read_text().split()))

# Part 1: Three most common IDs
result1 = prod(id for id, _ in counts.most_common(3))
print(result1)

# Part 2: Three least common IDs
result2 = prod(nsmallest(3, counts, key=counts.__getitem__))
print(result2)
