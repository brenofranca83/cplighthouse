import multiprocessing
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from git import Repo
from git.exc import GitError
from git.remote import RemoteProgress
from rich.progress import BarColumn, Progress, TimeElapsedColumn

from cplighthouse.core.exceptions import CPLightHouseException


class InvalidUrlOrDirectory(CPLightHouseException):
    pass


class GitCloneChildProcess:
    def __init__(
        self,
        git_clone_projects: list,
        clone_paths: list,
        progress: Progress,
        project_folders: list,
    ) -> None:
        self.git_clone_projects = git_clone_projects
        self.clone_paths = clone_paths
        self.progress = progress
        self.project_folders = project_folders
        self.manager = multiprocessing.Manager()
        self.progress_dict = self.manager.dict()
        self.futures = []
        self.num_cores = multiprocessing.cpu_count()
        self.executor = ProcessPoolExecutor(max_workers=2 * self.num_cores)

    def git_clone_child_process(self):
        for git_url in self.git_clone_projects:
            index = self.git_clone_projects.index(git_url)
            if self.clone_paths:
                clone_path = self.clone_paths[index]
            else:
                clone_path = sets_path(git_url, Path(), "")

            repo_name = extract_repo_name_from_url(git_url)
            task_id = self.progress.add_task(
                f"Cloning {repo_name} in {clone_path}", visible=False, total=100
            )
            self.futures.append(
                self.executor.submit(
                    make_git_clone_with_progress_handler,
                    self.progress_dict,
                    git_url,
                    task_id,
                    clone_path,
                )
            )
            self.project_folders.append(clone_path)


class GitProgressHandler(RemoteProgress):
    STEP_PERCENTAGE = 25
    STEP_COUNTING = 25  # 0-25%
    STEP_COMPRESSING = 50  # 25-50%
    STEP_RECEIVING = 75  # 50-75%

    def __init__(self, task_id, progress_dict):
        super().__init__()
        self.task_id = task_id
        self.progress_dict = progress_dict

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
            self.progress_dict[self.task_id] = percentage


def extract_repo_name_from_url(repo_url):
    url_parts = repo_url.split("/")
    repo_folder_git = url_parts[-1]
    repo_name = repo_folder_git.split(".")[0]
    return repo_name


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


def update_git_clone_processes(
    futures: list, progress_dict: dict, progress: Progress, overall_task
):
    while (n_finished := sum(future.done() for future in futures)) < len(futures):
        progress.update(overall_task, completed=n_finished, total=len(futures))
        for task_id, latest_percentage in progress_dict.items():
            # update the progress bar for this task:
            progress.update(
                task_id,
                completed=latest_percentage,
                total=100,
                visible=latest_percentage < 100,
            )


def make_git_clone_with_progress_handler(progress_dict, url, task_id, clone_path: str):
    git_handler = GitProgressHandler(task_id, progress_dict)
    clone_path = git_clone(url, progress_handler=git_handler, clone_path=clone_path)


def multiple_git_clones(
    project_folders: list, git_clone_projects: list, clone_paths: list
):

    with Progress(
        "[progress.description]{task.description}",
        BarColumn(),
        "[progress.percentage]{task.percentage:>3.0f}%",
        TimeElapsedColumn(),
        refresh_per_second=1,  # bit slower updates
    ) as progress:
        git_clone_processes = GitCloneChildProcess(
            git_clone_projects, clone_paths, progress, project_folders
        )
        overall_progress_task = progress.add_task("[green]All jobs progress:")
        git_clone_processes.git_clone_child_process()

        update_git_clone_processes(
            git_clone_processes.futures,
            git_clone_processes.progress_dict,
            progress,
            overall_progress_task,
        )

        # raise any errors:
        for future in git_clone_processes.futures:
            future.result()

    return project_folders
