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

        a, b, c = memory[ip + 1 : ip + 4]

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


def part1(data: str) -> int:
    program = list(map(int, data.strip().split(",")))

    return gravity_assist(program, 12, 2)


def part2(data: str) -> int:
    program = list(map(int, data.strip().split(",")))

    noun, verb = find_inputs(program, 19690720)

    return 100 * noun + verb


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
