Passos para conseguir contribuir em nosso projeto:
Todos os passos são pensados para usuários de Linux

Abra seu terminal e siga as instruções:

fazer update e dps upgrade:
sudo apt-get update
sudo apt-get upgrade

1-  Primeiro de tudo é necessário baixar o git, se vc não tiver use:
sudo apt-get install git

2-  Baixar o Pyenv

antes de baixar o pyenv propriamente dito é importante instalar algumas bibliotecas:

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


3-  Baixar o Poetry
Para instalar a versão mais recente do poetry vai nesse site: https://github.com/python-poetry/poetry e olhe as branches para achar qual é a mais atual. Após isso use:

curl -sSL https://install.python-poetry.org | python3 - --version <Versão escolhida>

Lembrando que a versão escolhida tem três números (X.X.X), se no site estiver versões apenas com 2 números use 0 como o último algarítmo

Agora iremos adicionar o poetry no PATH, faça o seguinte comando:
export PATH=$PATH:$HOME/.local/bin

4- Poetry Install
Caso desejo utilizar um ambiente virtual sempre use o comando <poetry shell> para ativar seu ambiente virtual (use exit para sair)

Agora iremos usar o poetry para baixar todas as dependências do projeto no diretório do projeto faça:
poetry install
5- Pre-commit e Commitizen

Para poder contribuir no projeto, é importante saber um pouco sobre pre-commit e commitizen, mas de antemão, os comandos mais utilizados são:

pre-commit

Esse comando roda todos os testes em que configuramos nesse repositório ( esse comando é automático quando você faz cz commit). Em exceção , na primeira vez que o comando é utilizado será instalado alguns plugins

Para poder commitar alguma mudança, vc pode usar um comando do commitizen:
    cz commit

Mesmo assim, é importante dar uma olhada nas documentações desses frameworks
Pre-commit:
https://pre-commit.com/
Commitizen:
https://commitizen-tools.github.io/commitizen/
