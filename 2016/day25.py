from itertools import count
from pathlib import Path

type Instruction = tuple[str, ...]

type MachineState = tuple[
    int,
    tuple[int, ...],
    int,
    tuple[Instruction, ...],
]


def produces_clock(
    program: list[Instruction],
    a: int,
) -> bool:
    registers = {"a": a, "b": 0, "c": 0, "d": 0}
    code = program.copy()
    program_state = tuple(code)

    pointer = 0
    expected = 0
    emitted = 0

    seen: dict[MachineState, int] = {}

    def value(operand: str) -> int:
        if operand in registers:
            return registers[operand]

        return int(operand)

    while 0 <= pointer < len(code):
        state: MachineState = (
            pointer,
            tuple(registers.values()),
            expected,
            program_state,
        )

        # An identical state proves that execution will repeat.
        if state in seen:
            return emitted > seen[state]

        seen[state] = emitted

        offset = 1

        match code[pointer]:
            case ["cpy", source, destination]:
                if destination in registers:
                    registers[destination] = value(source)

            case ["inc", register]:
                if register in registers:
                    registers[register] += 1

            case ["dec", register]:
                if register in registers:
                    registers[register] -= 1

            case ["jnz", condition, jump]:
                if value(condition) != 0:
                    offset = value(jump)

            case ["tgl", operand]:
                target = pointer + value(operand)

                if 0 <= target < len(code):
                    opcode, *args = code[target]

                    match len(args):
                        case 1:
                            opcode = "dec" if opcode == "inc" else "inc"

                        case 2:
                            opcode = "cpy" if opcode == "jnz" else "jnz"

                    code[target] = (opcode, *args)
                    program_state = tuple(code)

            case ["out", operand]:
                output = value(operand)

                if output != expected:
                    return False

                expected ^= 1
                emitted += 1

            case _:
                raise ValueError(f"Invalid instruction: {code[pointer]}")

        pointer += offset

    # A halted program cannot produce an infinite clock signal.
    return False


def part1(data: str) -> int:
    program = [tuple(line.split()) for line in data.splitlines()]

    return next(a for a in count(1) if produces_clock(program, a))


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
