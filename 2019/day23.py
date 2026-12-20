from pathlib import Path

if __package__:
    from .intcode import ExecutionStatus, Intcode, parse_program
else:
    from intcode import ExecutionStatus, Intcode, parse_program

NETWORK_SIZE = 50

NAT_ADDRESS = 255

NO_INPUT = -1


def poll(computer: Intcode) -> int | None:
    status, output = computer.run_until_event()

    if status is ExecutionStatus.HALTED:
        raise RuntimeError("NIC unexpectedly halted")

    if status is ExecutionStatus.OUTPUT:
        return output

    # The computer is requesting input with an empty queue.
    computer.inputs.append(NO_INPUT)

    status, output = computer.run_until_event()

    if status is ExecutionStatus.HALTED:
        raise RuntimeError("NIC unexpectedly halted")

    return output


def run_network(program: list[int]) -> tuple[int, int]:
    computers = [Intcode(program, [address]) for address in range(NETWORK_SIZE)]

    buffers: list[list[int]] = [[] for _ in range(NETWORK_SIZE)]

    nat: tuple[int, int] | None = None
    first_nat_y: int | None = None
    last_delivered_y: int | None = None

    while True:
        idle = True

        for computer, buffer in zip(computers, buffers, strict=True):
            if computer.inputs:
                idle = False

            output = poll(computer)

            if output is None:
                continue

            idle = False
            buffer.append(output)

            if len(buffer) < 3:
                continue

            destination, x, y = buffer
            buffer.clear()

            if destination == NAT_ADDRESS:
                if first_nat_y is None:
                    first_nat_y = y

                nat = (x, y)

            elif 0 <= destination < NETWORK_SIZE:
                computers[destination].inputs.extend((x, y))

            else:
                raise ValueError(f"Invalid network address: {destination}")

        # Check whether the entire network is idle.
        if (
            not idle
            or any(computer.inputs for computer in computers)
            or any(buffers)
            or nat is None
            or first_nat_y is None
        ):
            continue

        # Wake up computer zero with the latest NAT packet.
        x, y = nat
        computers[0].inputs.extend((x, y))

        if y == last_delivered_y:
            return first_nat_y, y

        last_delivered_y = y


def solve(data: str) -> tuple[int, int]:
    program = parse_program(data)

    part1, part2 = run_network(program)

    return part1, part2


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    answer1, answer2 = solve(data)
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")
