fazer uppdate e dps upgrade:
sudo apt-get update
sudo apt-get upgrade

Primeiro de tudo é necessário baixar o git, se vc não tiver use:
sudo apt-get install git

antes de baixar o pyenv, é importante instalar algumas bibliotecas:

sudo apt update; sudo apt install build-essential libssl-dev zlib1g-dev \
libbz2-dev libreadline-dev libsqlite3-dev curl \
libncursesw5-dev xz-utils tk-dev libxml2-dev libxmlsec1-dev libffi-dev liblzma-dev

agora, para baixar o pyenv em si:

curl -L https://github.com/pyenv/pyenv-installer/raw/master/bin/pyenv-installer | bash

agora use esse comando para adicionar comandos no bashrc:

echo 'export PYENV_ROOT="$HOME/.pyenv"' >> ~/.bashrc
echo 'command -v pyenv >/dev/null || export PATH="$PYENV_ROOT/bin:$PATH"' >> ~/.bashrc
echo 'eval "$(pyenv init -)"' >> ~/.bashrc

Agora, use pyenv versions para descobrir as versões de python que sua máquina tem (se aparecer apenas "system" use python3 --version)
vc precisa utilizar uma versão igual ou superior a 3.11, se vc já tiver uma versão válida, use:
pyenv global (versão)

se não, instale uma versão de sua preferência e que se encaixe em nossa condição:
pyenv install <versão escolhida>


O primeiro passo é baixar o poetry. Para instalar a versão mais recente vai nesse site: https://github.com/python-poetry/poetry e olhe as branches para achar qual é a mais atual. Após isso use:

curl -sSL https://install.python-poetry.org | python3 - --version (versão mais atual)

Agora iremos adicionar o poetry no PATH, faça o seguinte comando:
export PATH=$PATH:$HOME/.local/bin


Agora iremos usar o poetry para baixar todas as dependências do projeto no diretório do projeto faça:
poetry install

sempre use poetry shell para ativar seu ambiente virtual (use exit para sair)

Para testar se está funcionando:
poetry run python -m cplighthouse.cli identify-stack your_project_folder --json-output data.json
