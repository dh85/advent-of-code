from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Instruction:
    multiplier: int
    offset: int
    condition: str | None = None
    threshold: int = 0


def parse_instruction(line: str) -> Instruction:
    expression, _, condition = line.partition(" if ")

    match expression.split():
        case ["acc", "=", "acc", "+", value]:
            multiplier = 1
            offset = int(value)

        case ["acc", "=", value, "-", "acc"]:
            multiplier = -1
            offset = int(value)

        case _:
            raise ValueError(f"Invalid instruction: {line}")

    match condition.split():
        case []:
            return Instruction(multiplier, offset)

        case ["acc", ("<" | ">") as operator, threshold]:
            return Instruction(
                multiplier,
                offset,
                operator,
                int(threshold),
            )

        case _:
            raise ValueError(f"Invalid condition: {condition}")


def execute(program: list[Instruction], acc: int) -> int:
    for instruction in program:
        if (
            instruction.condition == "<"
            and acc >= instruction.threshold
        ):
            continue

        if (
            instruction.condition == ">"
            and acc <= instruction.threshold
        ):
            continue

        acc = instruction.multiplier * acc + instruction.offset

    return acc


type Interval = tuple[int, int]


def merge_intervals(
    intervals: list[Interval],
) -> list[Interval]:
    merged: list[Interval] = []

    for lo, hi in sorted(intervals):
        if lo > hi:
            continue

        if merged and lo <= merged[-1][1] + 1:
            previous_lo, previous_hi = merged[-1]
            merged[-1] = (previous_lo, max(previous_hi, hi))
        else:
            merged.append((lo, hi))

    return merged


def reverse_count(
    program: list[Instruction],
    target: int,
) -> int:
    intervals: list[Interval] = [(target, target)]

    for instruction in reversed(program):
        previous: list[Interval] = []
        offset = instruction.offset
        threshold = instruction.threshold

        for lo, hi in intervals:
            # Invert the entire interval.
            if instruction.multiplier == 1:
                a, b = lo - offset, hi - offset
            else:
                a, b = offset - hi, offset - lo

            match instruction.condition:
                case None:
                    previous.append((a, b))

                case "<":
                    # Instruction executed.
                    previous.append((a, min(b, threshold - 1)))

                    # Instruction skipped.
                    previous.append((max(lo, threshold), hi))

                case ">":
                    # Instruction executed.
                    previous.append((max(a, threshold + 1), b))

                    # Instruction skipped.
                    previous.append((lo, min(hi, threshold)))

        intervals = merge_intervals(previous)

    return sum(hi - lo + 1 for lo, hi in intervals)

program = [
    parse_instruction(line)
    for line in Path("day11.txt").read_text().splitlines()
]

# Part 1
print(execute(program, 2026))

# Part 2
print(reverse_count(program, 2026))
