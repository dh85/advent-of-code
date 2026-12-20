from itertools import permutations
from pathlib import Path

if __package__:
    from .intcode import Intcode, parse_program, run_intcode
else:
    from intcode import Intcode, parse_program, run_intcode


def thruster_signal(
    program: list[int],
    phases: tuple[int, ...],
) -> int:
    signal = 0

    for phase in phases:
        _, outputs = run_intcode(program, [phase, signal])

        if len(outputs) != 1:
            raise ValueError("Expected exactly one amplifier output")

        signal = outputs[0]

    return signal


def feedback_signal(
    program: list[int],
    phases: tuple[int, ...],
) -> int:
    amplifiers = [Intcode(program, [phase]) for phase in phases]

    amplifiers[0].inputs.append(0)

    last_output: int | None = None

    while not amplifiers[-1].halted:
        produced_output = False

        for i, amplifier in enumerate(amplifiers):
            if amplifier.halted:
                continue

            output = amplifier.run_until_output()

            if output is not None:
                next_amplifier = amplifiers[(i + 1) % len(amplifiers)]

                next_amplifier.inputs.append(output)
                produced_output = True

                if i == len(amplifiers) - 1:
                    last_output = output

        if not produced_output and not amplifiers[-1].halted:
            raise ValueError("Amplifier feedback loop deadlocked")

    if last_output is None:
        raise ValueError("Amplifier E produced no output")

    return last_output


def part1(data: str) -> int:
    program = parse_program(data)

    return max(thruster_signal(program, phases) for phases in permutations(range(5)))


def part2(data: str) -> int:
    program = parse_program(data)

    return max(
        feedback_signal(program, phases) for phases in permutations(range(5, 10))
    )


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
