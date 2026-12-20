from ast import literal_eval
from pathlib import Path

strings = Path("day08.txt").read_text().splitlines()

# Part 1
print(sum(
    len(text) - len(literal_eval(text))
    for text in strings
))

# Part 2
print(sum(
    2 + text.count('"') + text.count("\\")
    for text in strings
))
