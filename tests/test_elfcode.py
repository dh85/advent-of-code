from common.puzzles import load


def test_opcode_sample():
    day = load(2018, 16)
    assert day.matching_opcodes(([3, 2, 1, 1], [9, 2, 1, 2], [3, 2, 2, 1])) == {
        "addi",
        "mulr",
        "seti",
    }


def test_bound_program():
    day = load(2018, 19)
    data = (
        "#ip 0\nseti 5 0 1\nseti 6 0 2\naddi 0 1 0\n"
        "addr 1 2 3\nsetr 1 0 0\nseti 8 0 4\nseti 9 0 5"
    )
    assert day.part1(data) == 6
