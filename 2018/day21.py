from collections.abc import Iterator
from pathlib import Path

Instruction = tuple[str, int, int, int]


def parse_program(data: str) -> list[Instruction]:
    _, *lines = data.splitlines()

    program: list[Instruction] = []

    for line in lines:
        opcode, a, b, c = line.split()
        program.append((opcode, int(a), int(b), int(c)))

    return program


def halt_candidates(program: list[Instruction]) -> Iterator[int]:
    expected_opcodes = [
        "seti", "bani", "eqri", "addr", "seti",
        "seti", "bori", "seti", "bani", "addr",
        "bani", "muli", "bani", "gtir", "addr",
        "addi", "seti", "seti", "addi", "muli",
        "gtrr", "addr", "addi", "seti", "addi",
        "seti", "setr", "seti", "eqrr", "addr",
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


program = parse_program(Path("day21.txt").read_text())

part1, part2 = solve(program)

print(part1)
print(part2)
