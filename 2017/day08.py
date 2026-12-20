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


def solve(data: str) -> tuple[int, int]:
    registers: dict[str, int] = defaultdict(int)

    highest_ever = 0

    for line in data.splitlines():
        register, action, amount, _, target, comparison, value = line.split()

        registers.setdefault(register, 0)

        if comparisons[comparison](registers[target], int(value)):
            registers[register] += int(amount) if action == "inc" else -int(amount)
            highest_ever = max(highest_ever, registers[register])

    answer1 = max(registers.values())

    return answer1, highest_ever


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    answer1, answer2 = solve(data)
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")
