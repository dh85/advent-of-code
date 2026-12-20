from collections import defaultdict, deque
from math import prod
from pathlib import Path

type Destination = tuple[str, int]

type Rule = tuple[Destination, Destination]


def simulate(
    instructions: list[str],
) -> tuple[dict[tuple[int, int], int], dict[int, list[int]]]:
    bots: dict[int, list[int]] = defaultdict(list)
    outputs: dict[int, list[int]] = defaultdict(list)
    rules: dict[int, Rule] = {}

    # Parse initial microchips and distribution rules.
    for instruction in instructions:
        match instruction.split():
            case ["value", value, "goes", "to", "bot", bot]:
                bots[int(bot)].append(int(value))

            case [
                "bot",
                bot,
                "gives",
                "low",
                "to",
                low_type,
                low_id,
                "and",
                "high",
                "to",
                high_type,
                high_id,
            ]:
                rules[int(bot)] = (
                    (low_type, int(low_id)),
                    (high_type, int(high_id)),
                )

            case _:
                raise ValueError(f"Invalid instruction: {instruction}")

    ready = deque(bot for bot, chips in bots.items() if len(chips) == 2)

    comparisons: dict[tuple[int, int], int] = {}

    while ready:
        bot = ready.popleft()

        low, high = sorted(bots[bot])
        bots[bot].clear()

        comparisons[low, high] = bot

        for chip, (kind, destination) in zip((low, high), rules[bot], strict=True):
            if kind == "output":
                outputs[destination].append(chip)

            elif kind == "bot":
                bots[destination].append(chip)

                if len(bots[destination]) == 2:
                    ready.append(destination)

            else:
                raise ValueError(f"Invalid destination: {kind}")

    return comparisons, outputs


def solve(data: str) -> tuple[int, int]:
    instructions = data.splitlines()

    comparisons, outputs = simulate(instructions)

    answer1 = comparisons[17, 61]

    return answer1, prod(outputs[i][0] for i in range(3))


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    answer1, answer2 = solve(data)
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")
