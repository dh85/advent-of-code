from pathlib import Path

if __package__:
    from .intcode import parse_program, run_intcode
else:
    from intcode import parse_program, run_intcode


def diagnostic_code(program: list[int], system_id: int) -> int:
    _, outputs = run_intcode(program, [system_id])

    if not outputs:
        raise ValueError("No diagnostic output produced")

    if any(outputs[:-1]):
        raise ValueError(f"Diagnostic tests failed: {outputs[:-1]}")

    return outputs[-1]


def part1(data: str) -> int:
    program = parse_program(data)

    return diagnostic_code(program, 1)


def part2(data: str) -> int:
    program = parse_program(data)

    return diagnostic_code(program, 5)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
