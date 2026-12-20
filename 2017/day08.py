import operator
from collections import defaultdict
from pathlib import Path

comparisons = {
    ">": operator.gt,
    "<": operator.lt,
    ">=": operator.ge,
    "<=": operator.le,
    "==": operator.eq,
    "!=": operator.ne,
}

registers: dict[str, int] = defaultdict(int)
highest_ever = 0

for line in Path("day08.txt").read_text().splitlines():
    register, action, amount, _, target, comparison, value = line.split()

    registers.setdefault(register, 0)

    if comparisons[comparison](registers[target], int(value)):
        registers[register] += int(amount) if action == "inc" else -int(amount)
        highest_ever = max(highest_ever, registers[register])

# Part 1
print(max(registers.values()))

# Part 2
print(highest_ever)
