from math import isqrt
from pathlib import Path

type Instruction = tuple[str, int, int, int]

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

def sum_divisors(number: int) -> int:
    total = 0

    for divisor in range(1, isqrt(number) + 1):
        if number % divisor == 0:
            total += divisor

            partner = number // divisor

            if partner != divisor:
                total += partner

    return total


def run_optimised(
    ip_register: int,
    program: list[Instruction],
    initial_r0: int = 1,
) -> int:
    # Identify the target register from the divisor-testing loop.
    mul_opcode, _, _, product_register = program[3]
    eq_opcode, a, b, _ = program[4]

    if mul_opcode != "mulr" or eq_opcode != "eqrr":
        raise ValueError("Unexpected program structure")

    if a == product_register:
        target_register = b
    elif b == product_register:
        target_register = a
    else:
        raise ValueError("Cannot identify target register")

    registers = [initial_r0, 0, 0, 0, 0, 0]
    ip = 0

    # Execute only the initialisation instructions.
    # Instruction 1 begins the expensive divisor loop.
    while ip != 1:
        if not 0 <= ip < len(program):
            raise ValueError("Program halted before divisor loop")

        registers[ip_register] = ip

        opcode, a, b, c = program[ip]
        registers = execute(opcode, registers, a, b, c)

        ip = registers[ip_register] + 1

    target = registers[target_register]

    return registers[0] + sum_divisors(target)


def run_program(
    ip_register: int,
    program: list[Instruction],
    initial_r0: int = 0,
) -> list[int]:
    registers = [initial_r0, 0, 0, 0, 0, 0]
    ip = 0

    while 0 <= ip < len(program):
        registers[ip_register] = ip

        opcode, a, b, c = program[ip]
        registers = execute(opcode, registers, a, b, c)

        ip = registers[ip_register] + 1

    return registers


ip_register, program = parse_program(
    Path("day19.txt").read_text()
)

# Part 1: Original interpreter
print(run_program(ip_register, program)[0])

# Part 2: Optimised mathematical equivalent
print(run_optimised(ip_register, program, initial_r0=1))
