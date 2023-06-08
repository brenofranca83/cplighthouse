
# Steps to Contribute to Our Project
_All steps are intended for Linux users._

Open your terminal and follow the instructions:

## Update and Upgrade
First, update and upgrade your system:
```bash
sudo apt-get update
sudo apt-get upgrade
```

## Step 1: Install Git and Clone the Repository
If you don't have Git installed, run the following command:
```bash
sudo apt-get install git
```

Once Git is installed, clone our repository using the following command:
```bash
git clone https://gitlab.com/unicamp_laser/cplighthouse.git
```
This will create a local copy of the repository on your machine.

Remember to **restart your terminal** whenever you make changes to the bashrc file or the PATH variable to ensure the changes take effect.

## Step 2: Download Pyenv
Before downloading Pyenv itself, install some necessary libraries:
```bash
sudo apt update; sudo apt install build-essential libssl-dev zlib1g-dev \
libbz2-dev libreadline-dev libsqlite3-dev curl \
libncursesw5-dev xz-utils tk-dev libxml2-dev libxmlsec1-dev libffi-dev liblzma-dev
```
Now, download Pyenv itself:
```bash
curl -L https://github.com/pyenv/pyenv-installer/raw/master/bin/pyenv-installer | bash
```
Add Pyenv commands to the bashrc file:
```bash
echo 'export PYENV_ROOT="$HOME/.pyenv"' >> ~/.bashrc
echo 'command -v pyenv >/dev/null || export PATH="$PYENV_ROOT/bin:$PATH"' >> ~/.bashrc
echo 'eval "$(pyenv init -)"' >> ~/.bashrc
```
To discover the Python versions installed on your machine, use the following command:
```bash
pyenv versions
```
Make sure to use a version equal to or higher than 3.11. If you already have a valid version, set it as the global version:
```bash
pyenv global <version>
```
If you don't have a suitable version, install one of your preference using:
```bash
pyenv install <chosen version>
```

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
