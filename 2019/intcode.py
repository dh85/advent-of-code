from collections import deque
from collections.abc import Iterable
from enum import Enum, auto


class ExecutionStatus(Enum):
    OUTPUT = auto()
    WAITING_FOR_INPUT = auto()
    HALTED = auto()


class Intcode:
    def __init__(
        self,
        program: list[int],
        inputs: Iterable[int] = (),
    ) -> None:
        self.memory: dict[int, int] = dict(enumerate(program))
        self.inputs: deque[int] = deque(inputs)
        self.ip = 0
        self.relative_base = 0
        self.halted = False

    def clone(self) -> Intcode:
        computer = Intcode([])
        computer.memory = self.memory.copy()
        computer.inputs = self.inputs.copy()
        computer.ip = self.ip
        computer.relative_base = self.relative_base
        computer.halted = self.halted
        return computer

    def load(self, address: int) -> int:
        if address < 0:
            raise ValueError(f"Negative memory address: {address}")

        return self.memory.get(address, 0)

    def store(self, address: int, value: int) -> None:
        if address < 0:
            raise ValueError(f"Negative memory address: {address}")

        self.memory[address] = value

    def mode(self, offset: int) -> int:
        return self.load(self.ip) // (10 ** (offset + 1)) % 10

    def address(self, offset: int) -> int:
        parameter = self.load(self.ip + offset)

        match self.mode(offset):
            case 0:
                return parameter
            case 2:
                return self.relative_base + parameter
            case _:
                raise ValueError(f"Invalid address mode: {self.mode(offset)}")

    def read(self, offset: int) -> int:
        if self.mode(offset) == 1:
            return self.load(self.ip + offset)

        return self.load(self.address(offset))

    def write(self, offset: int, value: int) -> None:
        self.store(self.address(offset), value)

    def run_until_output(self) -> int | None:
        _, output = self.run_until_event()
        return output

    def run_until_event(
        self, *, instruction_limit: int | None = None
    ) -> tuple[ExecutionStatus, int | None]:
        """Run until output, input wait, or halt, with an optional instruction limit."""
        remaining = instruction_limit
        while not self.halted:
            if remaining is not None:
                if remaining <= 0:
                    raise RuntimeError("Intcode instruction limit exceeded")
                remaining -= 1
            opcode = self.load(self.ip) % 100

            match opcode:
                case 1:
                    self.write(3, self.read(1) + self.read(2))
                    self.ip += 4

                case 2:
                    self.write(3, self.read(1) * self.read(2))
                    self.ip += 4

                case 3:
                    if not self.inputs:
                        return ExecutionStatus.WAITING_FOR_INPUT, None

                    self.write(1, self.inputs.popleft())
                    self.ip += 2

                case 4:
                    output = self.read(1)
                    self.ip += 2
                    return ExecutionStatus.OUTPUT, output

                case 5:
                    self.ip = self.read(2) if self.read(1) != 0 else self.ip + 3

                case 6:
                    self.ip = self.read(2) if self.read(1) == 0 else self.ip + 3

                case 7:
                    self.write(3, int(self.read(1) < self.read(2)))
                    self.ip += 4

                case 8:
                    self.write(3, int(self.read(1) == self.read(2)))
                    self.ip += 4

                case 9:
                    self.relative_base += self.read(1)
                    self.ip += 2

                case 99:
                    self.halted = True
                    return ExecutionStatus.HALTED, None

                case _:
                    raise ValueError(f"Unknown opcode {opcode} at position {self.ip}")

        return ExecutionStatus.HALTED, None


def run_intcode(
    program: list[int],
    inputs: Iterable[int] = (),
) -> tuple[dict[int, int], list[int]]:
    computer = Intcode(program, inputs)
    outputs: list[int] = []

    while not computer.halted:
        output = computer.run_until_output()

        if output is not None:
            outputs.append(output)
        elif not computer.halted:
            raise ValueError("Intcode input exhausted")

    return computer.memory, outputs


def encode_ascii(text: str) -> list[int]:
    return list(map(ord, text))


def decode_ascii(values: Iterable[int]) -> str:
    return "".join(map(chr, values))


def parse_program(data: str) -> list[int]:
    return list(map(int, data.strip().split(",")))
