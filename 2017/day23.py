from collections import defaultdict
from math import isqrt
from pathlib import Path


def execute(
    program: list[list[str]],
    initial_a: int = 0,
) -> tuple[dict[str, int], int]:
    registers: dict[str, int] = defaultdict(int)
    registers["a"] = initial_a

    position = 0
    mul_count = 0

    def value(operand: str) -> int:
        return registers[operand] if operand.isalpha() else int(operand)

    while 0 <= position < len(program):
        match program[position]:
            case ["set", x, y]:
                registers[x] = value(y)

            case ["sub", x, y]:
                registers[x] -= value(y)

            case ["mul", x, y]:
                registers[x] *= value(y)
                mul_count += 1

            case ["jnz", x, y]:
                if value(x) != 0:
                    position += value(y)
                    continue

            case _:
                raise ValueError(f"Unknown instruction: {program[position]}")

        position += 1

    return registers, mul_count


def is_composite(number: int) -> bool:
    if number < 4:
        return False

    if number % 2 == 0:
        return True

    return any(number % divisor == 0 for divisor in range(3, isqrt(number) + 1, 2))


def optimise(program: list[list[str]]) -> int:
    # Execute only the initialisation instructions.
    registers, _ = execute(program[:8], initial_a=1)

    start = registers["b"]
    end = registers["c"]

    # Extract the increment from the outer loop.
    match program[-2]:
        case ["sub", "b", increment]:
            step = -int(increment)
        case _:
            raise ValueError("Unexpected program structure")

    if step <= 0 or end < start or (end - start) % step != 0:
        raise ValueError("Unexpected arithmetic sequence")

    return sum(is_composite(number) for number in range(start, end + 1, step))


def part1(data: str) -> int:
    program = [line.split() for line in data.splitlines()]

    _, mul_count = execute(program)

    return mul_count


def part2(data: str) -> int:
    program = [line.split() for line in data.splitlines()]

    return optimise(program)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
