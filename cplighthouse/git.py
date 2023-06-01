import subprocess
from pathlib import Path


def verifica_caminho(repo_url, base_path, clone_path):
    if clone_path == "":
        repo_name = repo_url.split("/")[-1].split(".")[0]
        result_path = base_path / repo_name
    else:
        result_path = base_path / clone_path

    return result_path


def executa_comando(repo_url, clone_path):
    command = ["git", "clone", repo_url, str(clone_path)]
    result = subprocess.run(command, capture_output=True, text=True, check=True)
    return result


def verifica_repo_clonado(clone_path):
    git_folder = clone_path / ".git"
    if not git_folder.exists() or not git_folder.is_dir():
        raise subprocess.CalledProcessError(
            1, "git clone", "A subpasta .git não foi encontrada."
        )


def verify_existing_directory(clone_path):
    if clone_path.exists():
        raise FileExistsError(f"O repositório já existe em: {clone_path}")


def git_clone(repo_url, clone_path=""):
    # Obter o nome do repositório
    base_path = Path()
    # Verificar se o caminho de clonagem personalizado foi fornecido
    clone_path = verifica_caminho(repo_url, base_path, clone_path)

    try:
        # Verificar se o diretório de destino já existe
        verify_existing_directory(clone_path)

        # Executar o comando de clonagem
        result = executa_comando(repo_url, clone_path)

        # Verificar se a clonagem foi bem-sucedida
        if result.returncode == 0:
            # Verificar a existência da subpasta .git
            verifica_repo_clonado(clone_path)

            # Reportar o caminho local
            print(f"Repositório clonado em: {clone_path}")
        else:
            raise subprocess.CalledProcessError(
                result.returncode, "git clone", result.stdout, result.stderr
            )

    except subprocess.CalledProcessError as e:
        raise subprocess.CalledProcessError(
            e.returncode, f"Erro ao clonar o repositório: {e.stderr}"
        ) from e
