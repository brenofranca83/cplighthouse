from rich.progress import BarColumn, Progress

from cplighthouse.git_parameter import GitProgressHandler, extract_repo_name_from_url


def make_progress():
    progress = Progress(
        "[progress.description]{task.description}",
        BarColumn(),
        "[progress.percentage]{task.percentage:>3.0f}%",
    )

    return progress


def make_git_handler(progress: Progress, git_url: str):
    repo_name = extract_repo_name_from_url(git_url)
    task_id = progress.add_task(f"[cyan]Cloning {repo_name}", total=100)
    git_handler = GitProgressHandler(task_id, progress.update)
    return git_handler
