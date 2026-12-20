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
                raise ValueError(
                    f"Invalid instruction: {program[pointer]}"
                )

        pointer += offset

    return registers


program = [
    line.replace(",", "").split()
    for line in Path("day23.txt").read_text().splitlines()
]

# Part 1 — Both registers start at 0
print(execute(program)["b"])

# Part 2 — Register a starts at 1
print(execute(program, a=1)["b"])
