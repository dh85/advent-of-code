from pathlib import Path

import pytest


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--local", action="store_true", help="Run personal answer regressions"
    )


def pytest_ignore_collect(collection_path: Path, config: pytest.Config) -> bool:
    return collection_path.name == "test_regression.py" and not config.getoption(
        "--local"
    )
