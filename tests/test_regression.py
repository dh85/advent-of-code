import tomllib

import pytest

from common.puzzles import ROOT, execute, input_path, load

answer_file = ROOT / "answers.local.toml"
answers = tomllib.loads(answer_file.read_text()) if answer_file.exists() else {}


@pytest.mark.parametrize("key,expected", answers.items())
def test_local_answers(key: str, expected: dict[str, str | int]):
    year, day = key.split(".day")
    path = input_path(int(year), int(day))
    if not path.exists():
        pytest.skip("Personal input unavailable")
    results = execute(load(int(year), int(day)), path.read_text())
    actual = {f"part{part}": str(answer) for part, answer, _ in results}
    assert {name: actual[name] for name in expected} == {
        name: str(value) for name, value in expected.items()
    }
