
# Steps to Contribute to Our Project
_All steps are intended for Linux users._

Open your terminal and follow the instructions:

## Step 1: Clone the Repository
Clone our repository using the following command:

<div class="termy">
``` console
$ git clone https://gitlab.com/unicamp_laser/cplighthouse.git
---> 100%
```
</div>

This will create a local copy of the repository on your machine.
??? tip "When installing any tools"
    Remember to **restart your terminal** whenever you make changes to the `.bashrc` file or any other shell config file, or even the `PATH` variable to ensure the changes take effect.

## Step 2: Download Pyenv
Before downloading Pyenv itself, install some necessary libraries:
<div class="termy">
``` console
$ sudo apt update; sudo apt install build-essential libssl-dev zlib1g-dev \
libbz2-dev libreadline-dev libsqlite3-dev curl \
libncursesw5-dev xz-utils tk-dev libxml2-dev libxmlsec1-dev libffi-dev liblzma-dev
---> 100%
```
</div>
Now, download Pyenv itself:
<div class="termy">
``` console
$ curl https://pyenv.run | bash
```
</div>

Add Pyenv commands to the `.bashrc` file:
<div class="termy">
``` console
$ echo 'export PYENV_ROOT="$HOME/.pyenv"' >> ~/.bashrc
$ echo 'command -v pyenv >/dev/null || export PATH="$PYENV_ROOT/bin:$PATH"' >> ~/.bashrc
$ echo 'eval "$(pyenv init -)"' >> ~/.bashrc
```
</div>

??? tip "What if using another shell?"
    Just replace `.bashrc` with whatever config file your shell uses.

To discover the Python versions installed on your machine, use the following command:
<div class="termy">
``` console
$ pyenv versions
  system
  3.10.9
* 3.11.1
  miniforge3-4.10.3-10
```
</div>
Make sure to use a version `equal to or higher than 3.11`. If you already have a valid version, set it as the global version:
<div class="termy">
``` console
$ pyenv global chosen-version
```
</div>
If you don't have a suitable version, install one of your preference using:
<div class="termy">
``` console
$ pyenv install chosen-version
```
</div>

## Step 3: Download Poetry
To install the latest version of [Poetry](https://python-poetry.org/) use the following command:
<div class="termy">
``` console
$ curl -sSL https://install.python-poetry.org | python3 -
---> 100%
```
</div>

To add Poetry to the `PATH`, run the following command:
<div class="termy">
``` console
$ export PATH=$PATH:$HOME/.local/bin
```
</div>
!!! warning "About the `PATH` variable"
    Make sure your shell finds `pyenv` first and `poetry` last in your `PATH` variable.

## Step 4: Poetry Install

!!! info
    Remember to use the following commands in the project directory

To download all project dependencies, run:
<div class="termy">
``` console
$ poetry install
---> 100%

```
</div>

!!! info
    If you want to use the poetry virtual environment, always use the command `poetry shell` to activate it. Use `exit` to exit the virtual environment.

    If you don't want to use the venv, just prefix your commands with `poetry run`.

## Step 5: Pre-commit and Commitizen
To contribute to the project, it's important to know a bit about [pre-commit](https://pre-commit.com/) and [Commitizen](https://commitizen-tools.github.io/commitizen/).

### Pre-commit

The pre-commit tool helps ensuring code quality and consistency. We can automatically run a series of checks and validations on our code before it is committed by integrating the pre-commit tool into our development workflow. This allows us to catch potential issues, such as formatting errors, syntax mistakes, or violations of coding standards early in the development process. With the pre-commit tool in place, we can maintain a higher level of code reliability, readability, and adherence to best practices, ultimately saving time and effort in the long run.

You can check what checks it performs by reading its configuration file `.pre-commit-config.yaml`.

Run the following command to install it inside a poetry shell:
<div class="termy">
``` console
$ pre-commit install
---> 100%
```
</div>

The pre-commit tool will run all the checks defined on `.pre-commit-config.yaml` every time you run a git commit.

!!! info
    Run `pre-commit run --all-files` to see the current state of your code if you are curious about it.

This command runs all the tests configured in this repository. It is automatically executed when you use `cz commit`. Note that the first time you use this command, some plugins will be installed.

### Commitizen
The Commitizen tool actively contributes to our project by automating the generation of new versions using semantic versioning ([semver](https://semver.org/)) principles. By incorporating Commitizen, our development team can consistently create commit messages in a structured format that adheres to semver conventions. This tool facilitates the automatic management of versioning by providing a user-friendly interface that guides us through the process. With Commitizen, we ensure that our version numbers accurately reflect the nature of changes made to our codebase. By embracing semver and utilizing Commitizen's capabilities, we streamline the process of generating new versions, enhancing code maintainability, and facilitating effective collaboration among team members.

To commit any changes, use the following Commitizen command:

<div class="termy">
``` console
$ cz commit
? Select the type of change you are committing (Use arrow keys)
 »<span style="color: yellow;"> fix:</span> A bug fix. Correlates with PATCH in SemVer
  <span style="color: yellow;"> feat:</span> A new feature. Correlates with MINOR in S...
  <span style="color: yellow;"> docs:</span> Documentation only changes
  <span style="color: yellow;"> style:</span> Changes that do not affect the meaning of...
  <span style="color: yellow;"> refactor:</span> A code change that neither fixes a bug...
  <span style="color: yellow;"> perf:</span> A code change that improves performance
  <span style="color: yellow;"> test:</span> Adding missing or correcting existing tests
  <span style="color: yellow;"> build:</span> Changes that affect the build system or ex...
  <span style="color: yellow;"> ci:</span> Changes to our CI configuration files and scr...
```
</div>

It will guide you to generate a clean commit message that helps us to automatically generate a new release version, and the `CHANGELOG.md` file.

## Step 6: Task commands

The task command is a command-line tool provided by [Taskipy](https://github.com/taskipy/taskipy), which is a Python library for automating tasks and workflows. This project uses Taskipy to make a lot of useful commands a lot simpler, so new contributors don't have to learn all the commands, they just use a much simpler command from Taskipy.

For example, new contributors don't have to learn all the parameters to run the documentation server, the automated tests, or lint their code. They just use a simple task command. The task commands are defined in the `pyproject.toml` file under the `[tool.taskipy.tasks]` section.

To use it, simply run:
<div class="termy">
``` console
$ task task-name
```
</div>
