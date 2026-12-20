import subprocess
import sys
from pathlib import Path

from common.puzzles import ROOT


def test_runner_from_other_directory(tmp_path: Path):
    example = subprocess.run(
        [sys.executable, str(ROOT / "run.py"), "2019", "18", "--example"],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=True,
    )
    assert "Part 1: 8" in example.stdout
    assert "Part 2: 8" in example.stdout


def test_runner_custom_input(tmp_path: Path):
    input_file = tmp_path / "example.txt"
    input_file.write_text("()())\n")
    result = subprocess.run(
        [
            sys.executable,
            str(ROOT / "run.py"),
            "2015",
            "1",
            "--input",
            str(input_file),
            "--part",
            "2",
            "--benchmark",
        ],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=True,
    )
    assert "Part 2: 5" in result.stdout
    assert "Part 1:" not in result.stdout
    assert "Execution time:" in result.stdout
