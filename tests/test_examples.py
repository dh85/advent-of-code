import pytest

from common.examples import EXAMPLES
from common.puzzles import execute, load, puzzles


@pytest.mark.parametrize("year,day,part,data,expected", EXAMPLES)
def test_example(year: int, day: int, part: int, data: str, expected: int | str):
    assert execute(load(year, day), data, part)[0][1] == expected


@pytest.mark.parametrize("year,day", puzzles())
def test_import(year: int, day: int, capsys: pytest.CaptureFixture[str]):
    module = load(year, day)
    assert any(hasattr(module, name) for name in ("part1", "solve", "solve_input"))
    assert capsys.readouterr().out == ""


def test_2026_small_input():
    data = "1 1 1 2 2 3 4"
    assert load(2026, 1).solve(data) == (6, 24)


def test_reindeer_race():
    day = load(2015, 14)
    racers = [
        day.Reindeer("Comet", 14, 10, 127),
        day.Reindeer("Dancer", 16, 11, 162),
    ]
    assert max(racer.distance_at(1000) for racer in racers) == 1120
    assert max(day.race_scores(racers, 1000).values()) == 689


def test_containers():
    assert load(2015, 17).count_combinations([20, 15, 10, 5, 5], 25) == (4, 3)


def test_dragon_checksum():
    assert load(2016, 16).dragon_checksum("10000", 20) == "01100"


def test_moon_system():
    day = load(2019, 12)
    moons = day.parse_moons(
        "<x=-1, y=0, z=2>\n<x=2, y=-10, z=-7>\n<x=4, y=-8, z=8>\n<x=3, y=5, z=-1>"
    )
    assert day.total_energy(moons, 10) == 179
    assert day.system_period(moons) == 2772


def test_fft_short_signal():
    assert load(2019, 16).fft(list(map(int, "12345678")), 4) == "01029498"


def test_recursive_bugs():
    day = load(2019, 24)
    layout = day.parse_layout("....#\n#..#.\n#..##\n..#..\n#....")
    assert day.count_recursive_bugs(layout, 10) == 99


def test_fft_rejects_unsupported_offset():
    with pytest.raises(ValueError, match="Message offset"):
        load(2019, 16).decode_message([1] * 8, repeats=1)


def test_network_nat():
    day = load(2019, 23)
    # Every NIC sends its address to the NAT once, then waits for input.
    program = [3, 100, 104, 255, 104, 0, 4, 100, 3, 101, 1105, 1, 8]
    assert day.run_network(program) == (0, 49)


def test_scaffold_alignment():
    day = load(2019, 17)
    view = (
        "..#..........\n"
        "..#..........\n"
        "#######...###\n"
        "#.#...#...#.#\n"
        "#############\n"
        "..#...#...#..\n"
        "..#####...^.."
    )
    assert day.alignment_sum(day.find_scaffolds(view)) == 76


def test_mine_cart_whitespace():
    day = load(2018, 13)
    track = (
        "/->-\\        \n"
        "|   |  /----\\\n"
        "| /-+--+-\\  |\n"
        "| | |  | v  |\n"
        "\\-+-/  \\-+--/\n"
        "  \\------/   "
    )
    assert day.part1(track) == "7,3"
