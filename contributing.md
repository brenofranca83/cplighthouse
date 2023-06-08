Steps to contribute to our project:
All steps are intended for Linux users.

Open your terminal and follow the instructions:

Update and then upgrade:
sudo apt-get update
sudo apt-get upgrade

1- First of all, you need to download Git. If you don't have it, use:
sudo apt-get install git

2- Download Pyenv

Before downloading Pyenv itself, it's important to install some libraries:

sudo apt update; sudo apt install build-essential libssl-dev zlib1g-dev \
libbz2-dev libreadline-dev libsqlite3-dev curl \
libncursesw5-dev xz-utils tk-dev libxml2-dev libxmlsec1-dev libffi-dev liblzma-dev

Now, to download Pyenv itself:

curl -L https://github.com/pyenv/pyenv-installer/raw/master/bin/pyenv-installer | bash

Now use this command to add commands to the bashrc:

echo 'export PYENV_ROOT="$HOME/.pyenv"' >> ~/.bashrc
echo 'command -v pyenv >/dev/null || export PATH="$PYENV_ROOT/bin:$PATH"' >> ~/.bashrc
echo 'eval "$(pyenv init -)"' >> ~/.bashrc

Now, use "pyenv versions" to discover the Python versions that your machine has (if only "system" appears, use "python3 --version").
You need to use a version equal to or higher than 3.11. If you already have a valid version, use:
pyenv global (version)

If not, install a version of your choice that meets our requirement:
pyenv install <chosen version>

3- Download Poetry
To install the latest version of Poetry, go to this website: https://github.com/python-poetry/poetry and check the branches to find the latest one. After that, use:

curl -sSL https://install.python-poetry.org | python3 - --version <chosen version>

Note that the chosen version has three numbers (X.X.X). If the website only has versions with two numbers, use 0 as the last digit.

Now we'll add Poetry to the PATH. Use the following command:
export PATH=$PATH:$HOME/.local/bin

4- Poetry Install
If you want to use a virtual environment, always use the command <poetry shell> to activate your virtual environment (use "exit" to exit).

Now we'll use Poetry to download all project dependencies. In the project directory, run:
poetry install

5- Pre-commit and Commitizen

To contribute to the project, it's important to know a bit about pre-commit and Commitizen. But beforehand, the most commonly used commands are:

pre-commit

This command runs all the tests that we've configured in this repository (this command is automatic when you use "cz commit"). Exceptionally, the first time you use the command, some plugins will be installed.

To commit any changes, you can use a commitizen command:
cz commit

However, it's important to take a look at the documentation of these frameworks:
Pre-commit:
https://pre-commit.com/
Commitizen:
https://commitizen-tools.github.io/commitizen/
