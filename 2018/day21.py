from collections.abc import Iterator
from pathlib import Path

if __package__:
    from .elfcode import Instruction
else:
    from elfcode import Instruction
if __package__:
    from .elfcode import parse_program as parse_bound_program
else:
    from elfcode import parse_program as parse_bound_program


def parse_program(data: str) -> list[Instruction]:
    return parse_bound_program(data)[1]


def halt_candidates(program: list[Instruction]) -> Iterator[int]:
    expected_opcodes = [
        "seti",
        "bani",
        "eqri",
        "addr",
        "seti",
        "seti",
        "bori",
        "seti",
        "bani",
        "addr",
        "bani",
        "muli",
        "bani",
        "gtir",
        "addr",
        "addi",
        "seti",
        "seti",
        "addi",
        "muli",
        "gtrr",
        "addr",
        "addi",
        "seti",
        "addi",
        "seti",
        "setr",
        "seti",
        "eqrr",
        "addr",
        "seti",
    ]

    if [instruction[0] for instruction in program] != expected_opcodes:
        raise ValueError("Unexpected assembly program structure")

    initial = program[5][1]
    or_mask = program[6][2]
    seed = program[7][1]
    byte_mask = program[8][2]
    addition_mask = program[10][2]
    multiplier = program[11][2]
    multiplication_mask = program[12][2]
    divisor = program[13][1]

    value = initial

    while True:
        work = value | or_mask
        value = seed

        while True:
            value = (value + (work & byte_mask)) & addition_mask
            value = (value * multiplier) & multiplication_mask

            if work < divisor:
                break

            work //= divisor

        yield value


def solve(program: list[Instruction]) -> tuple[int, int]:
    candidates = halt_candidates(program)

    first = next(candidates)
    last = first
    seen = {first}

    for value in candidates:
        if value in seen:
            return first, last

        seen.add(value)
        last = value

    raise RuntimeError("Candidate sequence terminated unexpectedly")


def solve_input(data: str) -> tuple[int, int]:
    program = parse_program(data)

    part1, part2 = solve(program)

    return part1, part2


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    answer1, answer2 = solve_input(data)
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")
