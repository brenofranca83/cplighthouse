# Steps to Contribute to Our Project (Linux Users)

Open your terminal and follow the instructions:

## Update and Upgrade
```bash
sudo apt-get update
sudo apt-get upgrade
```

## Step 1: Install Git
If you don't have Git, run the following command:
```bash
sudo apt-get install git
```

## Step 2: Download Pyenv

Before downloading Pyenv, install the required libraries:
```bash
sudo apt update; sudo apt install build-essential libssl-dev zlib1g-dev \
libbz2-dev libreadline-dev libsqlite3-dev curl \
libncursesw5-dev xz-utils tk-dev libxml2-dev libxmlsec1-dev libffi-dev liblzma-dev
```

Now, download Pyenv:
```bash
curl -L https://github.com/pyenv/pyenv-installer/raw/master/bin/pyenv-installer | bash
```

Add commands to the bashrc:
```bash
echo 'export PYENV_ROOT="$HOME/.pyenv"' >> ~/.bashrc
echo 'command -v pyenv >/dev/null || export PATH="$PYENV_ROOT/bin:$PATH"' >> ~/.bashrc
echo 'eval "$(pyenv init -)"' >> ~/.bashrc
```

Check available Python versions:
```bash
pyenv versions
```

Set a Python version equal to or higher than 3.11:
```bash
pyenv global <version>
```

If the desired version is not available, install it:
```bash
pyenv install <chosen version>
```

## Step 3: Download Poetry
Go to [Poetry's GitHub repository](https://github.com/python-poetry/poetry) and find the latest version. Then, run:
```bash
curl -sSL https://install.python-poetry.org | python3 - --version <chosen version>
```

Add Poetry to the PATH:
```bash
export PATH=$PATH:$HOME/.local/bin
```

## Step 4: Install Dependencies with Poetry
Activate the virtual environment (optional):
```bash
poetry shell
```

Download project dependencies:
```bash
poetry install
```

## Step 5: Pre-commit and Commitizen

To contribute to the project, familiarize yourself with pre-commit and Commitizen. Here are some commonly used commands:

### pre-commit
Run tests configured in this repository (automatically executed when using `cz commit`). The first time you use this command, plugins will be installed:
```bash
pre-commit
```

### cz commit
Use Commitizen to commit changes:
```bash
cz commit
```

Refer to the documentation for more information:

Pre-commit: [https://pre-commit.com/](https://pre-commit.com/)
Commitizen: [https://commitizen-tools.github.io/commitizen/](https://commitizen-tools.github.io/commitizen/)
