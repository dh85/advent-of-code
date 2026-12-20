from pathlib import Path


def execute(
    program: list[list[str]],
    a: int = 0,
    b: int = 0,
    c: int = 0,
    d: int = 0,
    optimise: bool = True,
) -> dict[str, int]:
    registers = {"a": a, "b": b, "c": c, "d": d}
    code = [instruction.copy() for instruction in program]

    pointer = 0

    def value(operand: str) -> int:
        if operand in registers:
            return registers[operand]

        return int(operand)

    while 0 <= pointer < len(code):
        if optimise:
            # Multiplication optimisation.
            match code[pointer : pointer + 6]:
                case [
                    ["cpy", source, temp],
                    ["inc", dest],
                    ["dec", temp2],
                    ["jnz", temp3, "-2"],
                    ["dec", counter],
                    ["jnz", counter2, "-5"],
                ] if (
                    temp == temp2 == temp3
                    and counter == counter2
                    and len({temp, dest, counter}) == 3
                    and all(r in registers for r in (temp, dest, counter))
                    and source not in (temp, dest, counter)
                    and value(source) > 0
                    and registers[counter] > 0
                ):
                    registers[dest] += value(source) * registers[counter]

                    registers[temp] = 0
                    registers[counter] = 0

                    pointer += 6
                    continue

            # Addition optimisation.
            match code[pointer : pointer + 3]:
                case [
                    ["inc", dest],
                    ["dec", counter],
                    ["jnz", condition, "-2"],
                ] if (
                    counter == condition
                    and dest != counter
                    and dest in registers
                    and counter in registers
                    and registers[counter] > 0
                ):
                    registers[dest] += registers[counter]
                    registers[counter] = 0

                    pointer += 3
                    continue

        # Ordinary instruction execution.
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
                    instruction = code[target]

                    match len(instruction):
                        case 2:
                            instruction[0] = "dec" if instruction[0] == "inc" else "inc"

                        case 3:
                            instruction[0] = "cpy" if instruction[0] == "jnz" else "jnz"

            case _:
                raise ValueError(f"Invalid instruction: {code[pointer]}")

        pointer += offset

    return registers


def part1(data: str) -> int:
    program = [line.split() for line in data.splitlines()]

    return execute(program, a=7)["a"]


def part2(data: str) -> int:
    program = [line.split() for line in data.splitlines()]

    return execute(program, a=12)["a"]


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
