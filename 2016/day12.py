from pathlib import Path


def execute(
    program: list[list[str]],
    a: int = 0,
    b: int = 0,
    c: int = 0,
    d: int = 0,
) -> dict[str, int]:
    registers = {"a": a, "b": b, "c": c, "d": d}
    pointer = 0

    def value(operand: str) -> int:
        if operand in registers:
            return registers[operand]

        return int(operand)

    while 0 <= pointer < len(program):
        offset = 1

        match program[pointer]:
            case ["cpy", source, destination]:
                registers[destination] = value(source)

            case ["inc", register]:
                registers[register] += 1

            case ["dec", register]:
                registers[register] -= 1

            case ["jnz", condition, jump]:
                if value(condition) != 0:
                    offset = value(jump)

            case _:
                raise ValueError(f"Invalid instruction: {program[pointer]}")

        pointer += offset

    return registers


def part1(data: str) -> int:
    program = [line.split() for line in data.splitlines()]

    return execute(program)["a"]


def part2(data: str) -> int:
    program = [line.split() for line in data.splitlines()]

    return execute(program, c=1)["a"]


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
