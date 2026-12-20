from itertools import product
from pathlib import Path


def run_intcode(program: list[int]) -> list[int]:
    memory = program.copy()
    ip = 0

    while True:
        opcode = memory[ip]

        if opcode == 99:
            return memory

        if opcode not in (1, 2):
            raise ValueError(f"Unknown opcode {opcode} at position {ip}")

        a, b, c = memory[ip + 1:ip + 4]

        match opcode:
            case 1:
                memory[c] = memory[a] + memory[b]

            case 2:
                memory[c] = memory[a] * memory[b]

        ip += 4


def gravity_assist(program: list[int], noun: int, verb: int) -> int:
    memory = program.copy()

    memory[1] = noun
    memory[2] = verb

    return run_intcode(memory)[0]


def find_inputs(program: list[int], target: int) -> tuple[int, int]:
    for noun, verb in product(range(100), repeat=2):
        if gravity_assist(program, noun, verb) == target:
            return noun, verb

    raise ValueError(f"No inputs produce {target}")


program = list(
    map(int, Path("day02.txt").read_text().strip().split(","))
)

# Part 1
print(gravity_assist(program, 12, 2))

# Part 2
noun, verb = find_inputs(program, 19690720)
print(100 * noun + verb)
