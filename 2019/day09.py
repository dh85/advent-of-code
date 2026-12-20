from pathlib import Path

if __package__:
    from .intcode import parse_program, run_intcode
else:
    from intcode import parse_program, run_intcode


def boost(program: list[int], mode: int) -> int:
    _, outputs = run_intcode(program, [mode])

    if len(outputs) != 1:
        raise ValueError(f"Unexpected BOOST output: {outputs}")

    return outputs[0]


def part1(data: str) -> int:
    program = parse_program(data)

    return boost(program, 1)


def part2(data: str) -> int:
    program = parse_program(data)

    return boost(program, 2)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
