from pathlib import Path


def execute(
    program: list[list[str]],
    a: int = 0,
    b: int = 0,
) -> dict[str, int]:
    registers = {"a": a, "b": b}
    pointer = 0

    while 0 <= pointer < len(program):
        offset = 1

        match program[pointer]:
            case ["hlf", register]:
                registers[register] //= 2

            case ["tpl", register]:
                registers[register] *= 3

            case ["inc", register]:
                registers[register] += 1

            case ["jmp", jump]:
                offset = int(jump)

            case ["jie", register, jump]:
                if registers[register] % 2 == 0:
                    offset = int(jump)

            case ["jio", register, jump]:
                if registers[register] == 1:
                    offset = int(jump)

            case _:
                raise ValueError(f"Invalid instruction: {program[pointer]}")

        pointer += offset

    return registers


def part1(data: str) -> int:
    program = [line.replace(",", "").split() for line in data.splitlines()]

    return execute(program)["b"]


def part2(data: str) -> int:
    program = [line.replace(",", "").split() for line in data.splitlines()]

    return execute(program, a=1)["b"]


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
