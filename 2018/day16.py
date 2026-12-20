import re
from pathlib import Path

type Sample = tuple[list[int], list[int], list[int]]

OPCODES = [
    "addr", "addi",
    "mulr", "muli",
    "banr", "bani",
    "borr", "bori",
    "setr", "seti",
    "gtir", "gtri", "gtrr",
    "eqir", "eqri", "eqrr",
]


def execute(
    opcode: str,
    registers: list[int],
    a: int,
    b: int,
    c: int,
) -> list[int]:
    result = registers.copy()

    match opcode:
        case "addr":
            result[c] = registers[a] + registers[b]
        case "addi":
            result[c] = registers[a] + b

        case "mulr":
            result[c] = registers[a] * registers[b]
        case "muli":
            result[c] = registers[a] * b

        case "banr":
            result[c] = registers[a] & registers[b]
        case "bani":
            result[c] = registers[a] & b

        case "borr":
            result[c] = registers[a] | registers[b]
        case "bori":
            result[c] = registers[a] | b

        case "setr":
            result[c] = registers[a]
        case "seti":
            result[c] = a

        case "gtir":
            result[c] = int(a > registers[b])
        case "gtri":
            result[c] = int(registers[a] > b)
        case "gtrr":
            result[c] = int(registers[a] > registers[b])

        case "eqir":
            result[c] = int(a == registers[b])
        case "eqri":
            result[c] = int(registers[a] == b)
        case "eqrr":
            result[c] = int(registers[a] == registers[b])

        case _:
            raise ValueError(f"Unknown opcode: {opcode}")

    return result


def parse_input(data: str) -> list[Sample]:
    samples: list[Sample] = []

    pattern = (
        r"Before:\s*\[([^\]]+)\]\s*\n"
        r"(\d+ \d+ \d+ \d+)\s*\n"
        r"After:\s*\[([^\]]+)\]"
    )

    for before, instruction, after in re.findall(pattern, data):
        samples.append((
            list(map(int, before.split(","))),
            list(map(int, instruction.split())),
            list(map(int, after.split(","))),
        ))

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
    candidates: dict[int, set[str]] = {
        number: set(OPCODES)
        for number in range(16)
    }

    # Narrow down candidates using every observed sample.
    for sample in samples:
        _, instruction, _ = sample
        number = instruction[0]

        candidates[number].intersection_update(
            matching_opcodes(sample)
        )

    mapping: dict[int, str] = {}

    # Resolve known opcodes and eliminate them from other sets.
    while candidates:
        if any(not possible for possible in candidates.values()):
            raise ValueError("Inconsistent opcode samples")

        resolved = [
            number
            for number, possible in candidates.items()
            if len(possible) == 1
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
        list(map(int, line.split()))
        for line in program.splitlines()
        if line.strip()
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


data = Path("day16.txt").read_text()
samples = parse_input(data)

# Part 1
print(sum(len(matching_opcodes(sample)) >= 3 for sample in samples))

# Part 2
mapping = identify_opcodes(samples)
program = parse_program(data)

print(run_program(program, mapping))
