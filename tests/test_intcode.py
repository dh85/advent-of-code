from importlib import import_module

import pytest

vm = import_module("2019.intcode")


@pytest.mark.parametrize(
    "program,inputs,expected",
    [
        ([1, 0, 0, 0, 4, 0, 99], [], [2]),
        ([1002, 4, 3, 4, 33], [], []),
        ([3, 0, 4, 0, 99], [42], [42]),
        ([1105, 1, 4, 99, 104, 7, 99], [], [7]),
        ([1106, 0, 4, 99, 104, 8, 99], [], [8]),
        ([1107, 1, 2, 0, 4, 0, 99], [], [1]),
        ([1108, 2, 2, 0, 4, 0, 99], [], [1]),
        ([109, 10, 203, 0, 204, 0, 99], [12], [12]),
        ([4, 1000, 99], [], [0]),
        ([1102, 34915192, 34915192, 7, 4, 7, 99, 0], [], [1219070632396864]),
    ],
)
def test_opcodes(program: list[int], inputs: list[int], expected: list[int]):
    assert vm.run_intcode(program, inputs)[1] == expected


def test_events():
    machine = vm.Intcode([3, 0, 4, 0, 99])
    assert machine.run_until_event() == (vm.ExecutionStatus.WAITING_FOR_INPUT, None)
    machine.inputs.append(0)
    assert machine.run_until_event() == (vm.ExecutionStatus.OUTPUT, 0)
    assert machine.run_until_event() == (vm.ExecutionStatus.HALTED, None)
    assert machine.run_until_event() == (vm.ExecutionStatus.HALTED, None)


def test_quine():
    program = [109, 1, 204, -1, 1001, 100, 1, 100, 1008, 100, 16, 101, 1006, 101, 0, 99]
    assert vm.run_intcode(program)[1] == program


def test_invalid_address_and_input():
    with pytest.raises(ValueError, match="Negative"):
        vm.run_intcode([109, -1, 204, 0, 99])
    with pytest.raises(ValueError, match="exhausted"):
        vm.run_intcode([3, 0, 99])


def test_clone():
    original = vm.Intcode([3, 0, 4, 0, 99])
    assert original.run_until_event()[0] is vm.ExecutionStatus.WAITING_FOR_INPUT
    clone = original.clone()
    original.inputs.append(3)
    clone.inputs.append(4)
    assert original.run_until_output() == 3
    assert clone.run_until_output() == 4
    assert original.memory[0] == 3
    assert clone.memory[0] == 4


def test_instruction_limit():
    machine = vm.Intcode([1105, 1, 0])
    with pytest.raises(RuntimeError, match="instruction limit"):
        machine.run_until_event(instruction_limit=10)
    assert machine.ip == 0
    assert not machine.halted


def test_ascii_roundtrip():
    assert vm.decode_ascii(vm.encode_ascii("north\n")) == "north\n"
