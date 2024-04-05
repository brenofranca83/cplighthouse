from pathlib import Path

from git import Repo
from git.remote import RemoteProgress
from rich.progress import BarColumn, Progress


class GitError(Exception):
    pass


class GitProgressHandler(RemoteProgress):
    def __init__(self, callback, progress, task_id):
        super().__init__()
        self.callback = callback
        self.progress = progress
        self.task_id = task_id

    def update(self, op_code, cur_count, max_count=None, message=""):
        if max_count:
            percentage = cur_count / max_count * 100
            self.callback(self.progress, self.task_id, percentage)


def update_progress(progress, task_id, percentage):
    progress.update(task_id, completed=int(percentage))


def sets_path(repo_url, base_path, clone_path):
    if isinstance(repo_url, list):
        result_path_str_list = []
        for url in repo_url:
            result_path_str = sets_path(url, base_path, clone_path)
            result_path_str_list.append(result_path_str)
        return result_path_str_list

    repo_name = extract_repo_name_from_url(repo_url)

    if not clone_path:
        result_path = (base_path / repo_name).resolve()
        result_path_str = str(result_path)

    elif Path(clone_path).is_absolute():
        result_path_str = clone_path

    else:
        result_path = (base_path / clone_path).resolve()
        result_path_str = str(result_path)

    return result_path_str


def extract_repo_name_from_url(repo_url):
    url_parts = repo_url.split("/")
    repo_folder_git = url_parts[-1]
    repo_name = repo_folder_git.split(".")[0]
    return repo_name


def git_clone(repo_url: str, clone_path="", base_path=""):
    base_path = Path(base_path)
    clone_path = sets_path(repo_url, base_path, clone_path)
    progress = Progress("[progress.description]{task.description}", BarColumn())

    with progress:
        try:
            task_id = progress.add_task("[cyan]Clonando", total=100)
            git_handler = GitProgressHandler(update_progress, progress, task_id)
            Repo.clone_from(
                repo_url,
                clone_path,
                progress=git_handler,
            )

        except Exception as e:
            if git_handler.error_lines:
                raise GitError("\n".join(git_handler.error_lines)) from e

            raise e

    return f"Repository cloned in: {clone_path}"
