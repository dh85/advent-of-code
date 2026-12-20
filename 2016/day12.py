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
                raise ValueError(
                    f"Invalid instruction: {program[pointer]}"
                )

        pointer += offset

    return registers


program = [
    line.split()
    for line in Path("day12.txt").read_text().splitlines()
]

# Part 1 — All registers start at zero
print(execute(program)["a"])

# Part 2 — Register c starts at one
print(execute(program, c=1)["a"])
