import re
from pathlib import Path

if __package__:
    from .elfcode import OPCODES, execute
else:
    from elfcode import OPCODES, execute

type Sample = tuple[list[int], list[int], list[int]]


def parse_input(data: str) -> list[Sample]:
    samples: list[Sample] = []

    pattern = (
        r"Before:\s*\[([^\]]+)\]\s*\n"
        r"(\d+ \d+ \d+ \d+)\s*\n"
        r"After:\s*\[([^\]]+)\]"
    )

    for before, instruction, after in re.findall(pattern, data):
        samples.append(
            (
                list(map(int, before.split(","))),
                list(map(int, instruction.split())),
                list(map(int, after.split(","))),
            )
        )

    return samples


def matching_opcodes(sample: Sample) -> set[str]:
    before, instruction, after = sample
    _, a, b, c = instruction

    matches: set[str] = set()

    for opcode in OPCODES:
        try:
            result = execute(opcode, before, a, b, c)
        except IndexError:
            continue

        if result == after:
            matches.add(opcode)

    return matches


def identify_opcodes(samples: list[Sample]) -> dict[int, str]:
    candidates: dict[int, set[str]] = {number: set(OPCODES) for number in range(16)}

    # Narrow down candidates using every observed sample.
    for sample in samples:
        _, instruction, _ = sample
        number = instruction[0]

        candidates[number].intersection_update(matching_opcodes(sample))

    mapping: dict[int, str] = {}

    # Resolve known opcodes and eliminate them from other sets.
    while candidates:
        if any(not possible for possible in candidates.values()):
            raise ValueError("Inconsistent opcode samples")

        resolved = [
            number for number, possible in candidates.items() if len(possible) == 1
        ]

        if not resolved:
            raise ValueError("Cannot uniquely determine opcode mapping")

        number = resolved[0]
        opcode = candidates.pop(number).pop()

        mapping[number] = opcode

        for possible in candidates.values():
            possible.discard(opcode)

    return mapping


def parse_program(data: str) -> list[list[int]]:
    # The final closing bracket belongs to the last sample.
    _, separator, program = data.rpartition("]")

    if not separator:
        raise ValueError("Missing instruction samples")

    return [
        list(map(int, line.split())) for line in program.splitlines() if line.strip()
    ]


def run_program(
    program: list[list[int]],
    mapping: dict[int, str],
) -> int:
    registers = [0, 0, 0, 0]

    for number, a, b, c in program:
        registers = execute(
            mapping[number],
            registers,
            a,
            b,
            c,
        )

    return registers[0]


def part1(data: str) -> int:
    samples = parse_input(data)

    return sum(len(matching_opcodes(sample)) >= 3 for sample in samples)


def part2(data: str) -> int:
    samples = parse_input(data)

    mapping = identify_opcodes(samples)

    program = parse_program(data)

    return run_program(program, mapping)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
