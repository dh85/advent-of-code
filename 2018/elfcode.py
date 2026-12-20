type Instruction = tuple[str, int, int, int]

OPCODES = [
    "addr",
    "addi",
    "mulr",
    "muli",
    "banr",
    "bani",
    "borr",
    "bori",
    "setr",
    "seti",
    "gtir",
    "gtri",
    "gtrr",
    "eqir",
    "eqri",
    "eqrr",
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


def parse_program(data: str) -> tuple[int, list[Instruction]]:
    binding, *lines = data.strip().splitlines()

    ip_register = int(binding.split()[1])

    program: list[Instruction] = []

    for line in lines:
        opcode, a, b, c = line.split()
        program.append((opcode, int(a), int(b), int(c)))

    return ip_register, program
