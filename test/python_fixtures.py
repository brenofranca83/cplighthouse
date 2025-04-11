from test.base_fixtures import create_project

from cplighthouse.plugins.stack_identification.python_identifier import (
    PythonIdentifierPlugin,
)


def get_python_identifier():
    return PythonIdentifierPlugin()


poetry_1_1_toml_file = """
    [tool.poetry]
    name = "project-paths"
    version = "1.1.1"
    description = "Access file paths from pyproject.toml"
    authors = ["Eddie Antonio Santos <eddieantonio@hey.com>"]
    license = "MIT"
    readme = "README.md"
    homepage = "https://github.com/eddieantonio/project-paths"
    repository = "https://github.com/eddieantonio/project-paths"
    keywords = ["pathlib", "pyproject.toml", "paths", "configuration"]
    classifiers = [
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ]
    include = ["project_paths/py.typed"]

    [tool.poetry.dependencies]
    python = "^3.8"
    toml = "^0.10.2"

    [tool.poetry.dev-dependencies]
    mypy = "^0.790"
    black = "^20.8b1"
    pytest = "^6.2.1"
    pytest-cov = "^2.10.1"
    coverage = {version = "^5.3.1", extras = ["toml"]}

    [tool.project-paths]
    tests = "tests/"
    absolute = "/bin"

    [tool.coverage.run]
    branch = true
    source = ["project_paths"]

    [tool.coverage.report]
    omit = ["tests/*"]
    exclude_lines = [
        "pragma: no cover",
        "^\\\\s*[.][.][.]\\\\s*$",
        "raise NotImplementedError",
    ]


    [build-system]
    requires = ["poetry-core>=1.0.0"]
    build-backend = "poetry.core.masonry.api"
"""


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

poetry_toml_file_with_project_section = """
    [project]
    name = "poetry-project-with-name-declared-in-project"
    dynamic = [ "version" ]

    [tool.poetry]
    version = "1.0"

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


def make_simple_poetry_python_project_with_toml_file(folder_path):
    project_file = {
        "pyproject.toml": poetry_simple_toml_file,
        "poetry.lock": None,
        "src/app.py": None,
    }
    return create_project(folder_path, project_file)


def make_poetry_1_1_python_project_with_toml_file(folder_path):
    project_file = {
        "pyproject.toml": poetry_1_1_toml_file,
        "poetry.lock": None,
        "src/app.py": None,
    }
    return create_project(folder_path, project_file)


def make_poetry_python_project_with_toml_file_with_a_project_section(folder_path):
    project_file = {
        "pyproject.toml": poetry_toml_file_with_project_section,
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
