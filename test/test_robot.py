from pathlib import Path

import pytest
from robot import run_cli


@pytest.mark.robot
def test_all_robot_tests():
    print(
        "\n",
        "==============================Robot Tests====================================",
        "\n",
    )
    robot_test_files = [
        path for path in Path(".").glob("**/*") if path.suffix == ".robot"
    ]

    rc = run_cli(robot_test_files, exit=False)
    assert rc == 0
