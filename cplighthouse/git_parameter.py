from pathlib import Path

from git import Repo
from git.exc import GitError
from git.remote import RemoteProgress

from cplighthouse.core.exceptions import CPLightHouseException


class InvalidUrlOrDirectory(CPLightHouseException):
    pass


class GitProgressHandler(RemoteProgress):
    STEP_PERCENTAGE = 25
    STEP_COUNTING = 25  # 0-25%
    STEP_COMPRESSING = 50  # 25-50%
    STEP_RECEIVING = 75  # 50-75%

    def __init__(self, task_id, callback):
        super().__init__()
        self.task_id = task_id
        self.callback = callback

    def percentage_progress(self, op_code, cur_count, max_count=None):
        step_percentage = (cur_count / max_count) * self.STEP_PERCENTAGE
        if op_code in (
            self.COUNTING,
            self.COUNTING | self.BEGIN,
            self.COUNTING | self.END,
        ):
            total_percentage = step_percentage

        elif op_code in (
            self.COMPRESSING,
            self.COMPRESSING | self.BEGIN,
            self.COMPRESSING | self.END,
        ):
            total_percentage = self.STEP_COUNTING + step_percentage

        elif op_code in (
            self.RECEIVING,
            self.RECEIVING | self.BEGIN,
            self.RECEIVING | self.END,
        ):
            total_percentage = self.STEP_COMPRESSING + step_percentage

        else:
            total_percentage = self.STEP_RECEIVING + step_percentage

        return total_percentage

    def update(self, op_code, cur_count, max_count=None, message=""):
        if max_count:
            percentage = self.percentage_progress(op_code, cur_count, max_count)
            self.callback(self.task_id, completed=percentage)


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


def git_clone(repo_url: str, clone_path="", base_path="", progress_handler=None):
    base_path = Path(base_path)
    clone_path = sets_path(repo_url, base_path, clone_path)

    try:
        Repo.clone_from(
            repo_url,
            clone_path,
            progress=progress_handler,
        )

    except GitError as e:
        if progress_handler is not None and progress_handler.error_lines:
            raise GitError("\n".join(progress_handler.error_lines)) from e

        raise e

    return clone_path
