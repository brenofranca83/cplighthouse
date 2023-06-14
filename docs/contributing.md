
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
To install the latest version of Poetry, visit the following website: https://github.com/python-poetry/poetry and check the branches to find the latest version. Then, use the following command:
```bash
curl -sSL https://install.python-poetry.org | python3 - --version <chosen version>
```
Remember to replace `<chosen version>` with the actual version number. If the website only provides versions with two numbers, use 0 as the last digit.
To add Poetry to the PATH, run the following command:
```bash
export PATH=$PATH:$HOME/.local/bin
```

`Remember to use these commands in the project directory`

## Step 4: Poetry Install
If you want to use a virtual environment, always use the command `poetry shell` to activate your virtual environment. Use `exit` to exit the virtual environment.

To download all project dependencies, navigate to the project directory and run:
```bash
poetry install
```

## Step 5: Pre-commit and Commitizen
To contribute to the project, it's important to know a bit about pre-commit and Commitizen. However, the most commonly used commands are:

**pre-commit**

This command runs all the tests configured in this repository. It is automatically executed when you use `cz commit`. Note that the first time you use this command, some plugins will be installed.

To commit any changes, use the following Commitizen command:

```bash
cz commit
```
Make sure to read the documentation of these frameworks for further details:

Pre-commit: https://pre-commit.com/
Commitizen: https://commitizen-tools.github.io/commitizen/
Remember to restart your terminal whenever you make changes to the bashrc file or the PATH variable to ensure the changes take effect.
