fazer uppdate e dps upgrade:
sudo apt-get update
sudo apt-get upgrade


Baixar o pyenv, ensinar a acessar o bashrc
antes de baixar o pyenv, é importante instalar algumas bibliotecas:
sudo apt-get install -y build-essential libssl-dev zlib1g-dev libbz2-dev libreadline-dev libsqlite3-dev wget curl llvm gettext libncurses5-dev tk-dev tcl-dev blt-dev libgdbm-dev git python-dev python3-dev aria2 vim libnss3-tools python3-venv liblzma-dev libpq-dev

agora, para baixar o pyenv em si:
curl -L https://github.com/pyenv/pyenv-installer/raw/master/bin/pyenv-installer | bash

entre no arquivo bashrc (é um arquivo oculto que geralmente está na /home) e abra em um editor de texto, no arquivo cole os comandos abaixo:
export PYENV_ROOT=”$HOME/.pyenv”

export PATH=”$PYENV_ROOT/bin:$PATH”

if command -v pyenv 1>/dev/null 2>&1; then

eval “$(pyenv init –path)”

fi

Agora, use pyenv versions para descobrir as versões de python que sua máquina tem, vc precisa utilizar uma versão igual ou superior a 3.11, se vc já tiver uma versão válida, use:
pyenv global (versão)

se não, instale uma versão de sua preferência e que se encaixe em nossa condição:
pyenv install <versão escolhida>


O primeiro passo é baixar o poetry. Para instalar a versão mais recente vai nesse site: ~/.local/share/pypoetry/venv/bin/poetry e olhe as branches para achar qual é a mais atual. Após isso use:
curl -sSL https://install.python-poetry.org | python3 - --version (versão mais atual)

Agora iremos adicionar o poetry no PATH, abra o arquivo bashrc e coloque isto:
~/.local/share/pypoetry/venv/bin/poetry

Agora iremos usar o git para clonar nosso repositório, se vc não tem o git use:

sudo apt install git

e agora use:

git clone https://gitlab.com/unicamp_laser/cplighthouse.git

Agora iremos usar o poetry para baixar todas as dependências do projeto

no diretório do projeto faça:
poetry install

Para testar se está funcionando:
poetry run python -m cplighthouse.cli identify-stack your_project_folder --json-output data.json
