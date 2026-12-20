from math import isqrt
from pathlib import Path

if __package__:
    from .elfcode import Instruction, execute, parse_program
else:
    from elfcode import Instruction, execute, parse_program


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


def part1(data: str) -> int:
    ip_register, program = parse_program(data)

    return run_program(ip_register, program)[0]


def part2(data: str) -> int:
    ip_register, program = parse_program(data)

    return run_optimised(ip_register, program, initial_r0=1)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
