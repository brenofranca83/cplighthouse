from pathlib import Path

import pytest
from rich.console import Console
from robot import run_cli


@pytest.mark.robot
def test_all_robot_tests():
    console = Console()
    console.line()
    console.rule("Running Robot Tests")
    robot_test_files = [path for path in Path(".").rglob("*.robot")]

    rc = run_cli(robot_test_files, exit=False)
    assert rc == 0
