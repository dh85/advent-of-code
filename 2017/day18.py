from __future__ import annotations

from collections import defaultdict, deque
from pathlib import Path


class Computer:
    def __init__(self, program: list[list[str]], program_id: int = 0):
        self.program = program
        self.registers: dict[str, int] = defaultdict(int)
        self.registers["p"] = program_id
        self.position = 0
        self.queue: deque[int] = deque()
        self.sent = 0
        self.last_sound: int | None = None
        self.recovered: int | None = None

    def value(self, operand: str) -> int:
        if operand.isalpha():
            return self.registers[operand]
        return int(operand)

    def step(self, other: Computer | None = None) -> bool:
        if not 0 <= self.position < len(self.program):
            return False

        match self.program[self.position]:
            case ["snd", x]:
                if other is None:
                    self.last_sound = self.value(x)
                else:
                    other.queue.append(self.value(x))
                    self.sent += 1

            case ["set", x, y]:
                self.registers[x] = self.value(y)

            case ["add", x, y]:
                self.registers[x] += self.value(y)

            case ["mul", x, y]:
                self.registers[x] *= self.value(y)

            case ["mod", x, y]:
                self.registers[x] %= self.value(y)

            case ["rcv", x]:
                if other is None:
                    if self.value(x) != 0:
                        self.recovered = self.last_sound
                        return False
                else:
                    if not self.queue:
                        return False

                    self.registers[x] = self.queue.popleft()

            case ["jgz", x, y]:
                if self.value(x) > 0:
                    self.position += self.value(y)
                    return True

            case _:
                raise ValueError(f"Unknown instruction: {self.program[self.position]}")

        self.position += 1
        return True


def recover(program: list[list[str]]) -> int:
    computer = Computer(program)

    while computer.step():
        pass

    if computer.recovered is None:
        raise RuntimeError("No sound recovered")

    return computer.recovered


def duet(program: list[list[str]]) -> int:
    computer0 = Computer(program, program_id=0)
    computer1 = Computer(program, program_id=1)

    while True:
        progressed0 = computer0.step(computer1)
        progressed1 = computer1.step(computer0)

        if not progressed0 and not progressed1:
            return computer1.sent


def part1(data: str) -> int:
    program = [line.split() for line in data.splitlines()]

    return recover(program)


def part2(data: str) -> int:
    program = [line.split() for line in data.splitlines()]

    return duet(program)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
