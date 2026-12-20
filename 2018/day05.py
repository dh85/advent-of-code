from pathlib import Path


def react(polymer: str) -> str:
    stack: list[str] = []

    for unit in polymer:
        if stack and stack[-1] == unit.swapcase():
            stack.pop()
        else:
            stack.append(unit)

    return "".join(stack)


def shortest_polymer(polymer: str) -> int:
    reduced = react(polymer)

    return min(
        len(react(reduced.replace(unit, "").replace(unit.upper(), "")))
        for unit in set(polymer.lower())
    )


polymer = Path("day05.txt").read_text().strip()

# Part 1
reduced = react(polymer)
print(len(reduced))

# Part 2
print(shortest_polymer(polymer))
