import os
import subprocess


def git_clone():
    repo_url = input("Digite a URL do repositório: ")
    clone_path = input(
        "Digite o caminho de destino para clonar o repositório (deixe em branco para usar o padrão): "
    )

    # Obter o nome do repositório
    repo_name = repo_url.split("/")[-1].replace(".git", "")

    # Verificar se o caminho de clonagem personalizado foi fornecido
    if clone_path == "":
        clone_path = os.path.abspath(repo_name)
    else:
        clone_path = os.path.abspath(os.path.join(clone_path, repo_name))

    try:
        # Verificar se o diretório de destino já existe
        if os.path.exists(clone_path):
            print(f"O repositório já existe em: {clone_path}")
            return

        # Executar o comando de clonagem
        command = ["git", "clone", repo_url, clone_path]
        result = subprocess.run(command, capture_output=True, text=True, check=True)

        # Verificar se a clonagem foi bem-sucedida
        if result.returncode == 0:
            # Reportar o caminho local
            print(f"Repositório clonado em: {clone_path}")
        else:
            print("Falha ao clonar o repositório.")

    except subprocess.CalledProcessError as e:
        print(f"Erro ao clonar o repositório: {e.stderr}")


# Chamada da função
git_clone()
