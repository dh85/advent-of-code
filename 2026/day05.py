from collections.abc import Callable
from pathlib import Path


def parse_button(button: str) -> Callable[[int], int]:
    label = button[1:-1]

    if label == "oct":
        return lambda n: int(format(n, "o"))

    if label == "bksp":
        return lambda n: n // 10

    if label.startswith("*"):
        factor = int(label[1:])
        return lambda n: n * factor

    if label.startswith("/"):
        divisor = int(label[1:])
        return lambda n: n // divisor

    if "->" in label:
        source, target = label.split("->")
        return lambda n: int(str(n).replace(source, target))

    value = int(label)
    multiplier = 10 ** len(label)
    return lambda n: n * multiplier + value


def reachable_numbers(
    buttons: list[str],
    presses: int | None = None,
    max_value: int | None = None,
) -> set[int]:
    operations = list(map(parse_button, buttons))

    visited = {0}
    frontier = {0}
    depth = 0

    while frontier and (presses is None or depth < presses):
        next_frontier = set()

        for number in frontier:
            for operation in operations:
                result = operation(number)

                if max_value is not None and result > max_value:
                    continue

                if result not in visited:
                    next_frontier.add(result)

        visited.update(next_frontier)
        frontier = next_frontier
        depth += 1

    return visited


buttons = Path("day05.txt").read_text().split()

# Part 1
print(sum(reachable_numbers(buttons, presses=3)))

# Part 2
print(sum(reachable_numbers(buttons, max_value=9999)))
