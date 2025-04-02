from test.base_fixtures import create_project
from pathlib import Path

from cplighthouse.plugins.stack_identification.python_identifier import (
    PythonIdentifierPlugin,
)


def get_python_identifier():
    return PythonIdentifierPlugin()


poetry_simple_toml_file = """
    [tool.poetry]
    name = "poetry-project-example"
    version = "0.1.0"
    description = "Simple example of a valid toml file"
    authors = [
        "Alex Tanaka <alex.tanaka.dev@example.com>",
    ]
    readme = "README.md"

    [tool.poetry.dependencies]
    python = "^3.11"


    [tool.poetry.group.dev.dependencies]
    taskipy = "^1.14.1"

    [build-system]
    requires = ["poetry-core"]
    build-backend = "poetry.core.masonry.api"

    [tool.black]
    line-length = 79

    [tool.taskipy.tasks]
    test = { cmd="python -m unittest discover -v" , help="run test suite"}
"""

simple_toml_file = """
    [build-system]
    requires = ["hatchling"]
    build-backend = "hatchling.build"

    [project]
    name = "simple-project-example"
    version = "2020.0.0"
    dependencies = [
      "httpx",
      "gidgethub[httpx]>4.0.0",
      "django>2.1; os_name != 'nt'",
      "django>2.0; os_name == 'nt'",
    ]
    requires-python = ">=3.8"
    authors = [
      {name = "Pradyun Gedam", email = "pradyun@example.com"},
      {name = "Tzu-Ping Chung", email = "tzu-ping@example.com"},
      {name = "Another person"},
      {email = "different.person@example.com"},
    ]
    maintainers = [
      {name = "Brett Cannon", email = "brett@example.com"}
    ]
    description = "Lovely Spam! Wonderful Spam!"
    readme = "README.rst"
    license = "MIT"  # or license = {file = "LICENSE.txt"} for legacy declaration
    license-files = ["LICEN[CS]E.*"]
    keywords = ["egg", "bacon", "sausage", "tomatoes", "Lobster Thermidor"]
    classifiers = [
      "Development Status :: 4 - Beta",
      "Programming Language :: Python"
    ]

    [project.optional-dependencies]
    gui = ["PyQt5"]
    cli = [
      "rich",
      "click",
    ]

    [project.urls]
    Homepage = "https://example.com"
    Documentation = "https://readthedocs.org"
    Repository = "https://github.com/me/spam.git"
    "Bug Tracker" = "https://github.com/me/spam/issues"
    Changelog = "https://github.com/me/spam/blob/master/CHANGELOG.md"

    [project.scripts]
    spam-cli = "spam:main_cli"

    [project.gui-scripts]
    spam-gui = "spam:main_gui"

    [project.entry-points."spam.magical"]
    tomatoes = "spam:main_tomatoes"
"""

invalid_toml_file = """
    name = MyProject
    authors = ["Alice", 42, true]
    dependencies = { flask = "2.1", django = "3.2"
    release_date = 2024-03-25 12:00:00
    description = "This is a description with an unescaped "quote" inside."
    version = "1.0.0"
    version = "2.0.0"
    keywords = ["python", "toml",]

    [database]
    host = "localhost"

    [database]
    host = "127.0.0.1"
"""

rust_toml = """
  [package]
  name = "example_project"
  version = "0.1.0"
  authors = ["John Doe <john.doe@example.com>"]
  edition = "2021"
  description = "An example Rust project using Cargo"

  [dependencies]
  serde = "1.0"
  toml = "0.5"
  regex = "1"

  [dev-dependencies]
  tokio = { version = "1", features = ["full"] }

  [profile.release]
  opt-level = 3
  debug = false

  [workspace]
  members = ["crate_a", "crate_b"]

  [[bin]]
  name = "example_binary"
  path = "src/main.rs"
"""

pytest_one_regular_and_one_skipped_test = """
    import pytest


    @pytest.mark.skip(reason="Feature not ready yet")
    def test_skipped():
        assert True

    def test_runs_normally():
        assert 2 + 2 == 4
"""


def make_simple_poetry_python_project_with_toml_file(folder_path):
    project_file = {
        "pyproject.toml": poetry_simple_toml_file,
        "poetry.lock": None,
        "src/app.py": None,
    }
    return create_project(folder_path, project_file)


def make_simple_python_project_with_toml_file(folder_path):
    project_file = {
        "pyproject.toml": simple_toml_file,
        "poetry.lock": None,
        "src/app.py": None,
    }
    return create_project(folder_path, project_file)


def make_simple_python_project_with_invalid_toml_file(folder_path):
    project_file = {
        "pyproject.toml": invalid_toml_file,
        "poetry.lock": None,
        "src/app.py": None,
    }
    return create_project(folder_path, project_file)


def make_python_project_with_8_src_files(folder_path):
    project_file = {
        "pyproject.toml": poetry_simple_toml_file,
        "main.py": None,
        "README.md": None,
        "src/__init__.py": None,
        "src/app.py": None,
        "src/config.py": None,
        "src/database.py": None,
        "src/models.py": None,
        "tests/test_app.py": None,
        "tests/test_database.py": None,
    }
    return create_project(folder_path, project_file)


def make_rust_project_with_toml_file(folder_path):
    project_file = {
        "cargo.toml": rust_toml,
        "README.md": None,
        "src/main.rs": None,
        "src/lib.rs": None,
        "tests/integration_test.rs": None,
    }
    return create_project(folder_path, project_file)


def make_pytest_project_with_one_tc(folder_path):
    project_path = "pyproject.toml"
    test_folder = Path("src") / "test_project" / "tests"
    test_path = test_folder / "test_one_regular_and_one_skipped_test.py"
    test_path_str = str(test_path)
    project_files = {
        project_path: poetry_simple_toml_file,
        test_path_str: pytest_one_regular_and_one_skipped_test,
    }

    return create_project(folder_path, project_files)
