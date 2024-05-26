from collections import defaultdict
from pathlib import Path
from typing import Annotated, ContextManager, List

import questionary
import typer
from pathvalidate import ValidationError, validate_filepath
from rich.console import Console
from rich.progress import Progress
from rich.prompt import IntPrompt
from rich.table import Table

from cplighthouse.__init__ import __version__
from cplighthouse.core.abstract_layer import ProjectMetadata
from cplighthouse.core.detector import detect_technical_challenges, identify_stacks
from cplighthouse.core.exceptions import OperationCanceled
from cplighthouse.core.managers import DetectorPluginFactory, IdentifierPluginFactory
from cplighthouse.git_parameter import (
    InvalidUrlOrDirectory,
    extract_repo_name_from_url,
    git_clone,
    sets_path,
)
from cplighthouse.rich import make_git_handler, make_progress

app = typer.Typer()

console = Console()


def decorated_identify_stacks(
    managers: List[ContextManager], **kwargs
) -> List[ProjectMetadata]:
    options = defaultdict(dict)
    options.update(kwargs)
    stacks_list = identify_stacks(managers, options)
    return stacks_list


@app.command()
def version():
    """
    Print the current version of cplighthouse cli
    """
    console.print(f"Version [bold green]{__version__}[/bold green]")


def html_report_path_verification(path):
    if not path:
        return ""
    path = Path(path)

    if "html" not in path.suffix:
        raise typer.BadParameter(f"{path.name} is not an html filename.")

    try:
        if path.is_absolute():
            validate_filepath(path, platform="auto")
        else:
            validate_filepath(path)
    except ValidationError as e:
        raise typer.BadParameter(str(e))

    return str(path)


html_report_option = Annotated[
    str,
    typer.Option(
        prompt="Write the HTML report filename/path",
        prompt_required=False,
        help="html report",
        dir_okay=False,
        callback=html_report_path_verification,
    ),
]
projects_help = (
    "Projects to scan for tech stacks, must be folder paths and/or a git URLs"
)
git_help = (
    "Git URL to scan for tech stacks, the git repo will "
    "be cloned to the indicated folder that must be empty"
)
json_help = "Write output to a JSON file"


def is_git_url(git_url: str):
    return git_url.startswith(("git@", "https://", "http://", "git://"))


def edit_clone_paths(git_clone_projects: list, project_folders: list):
    checkbox_message = []
    clone_paths = []
    for git_project in git_clone_projects:
        clone_path = sets_path(git_project, Path("."), "")
        clone_paths.append(clone_path)
        message = f"{git_project} will be cloned in {clone_path}"
        checkbox_message.append(message)

    paths_to_change = questionary.checkbox(
        "Want you to change some path?", choices=checkbox_message
    ).ask()
    for path in paths_to_change:
        index = checkbox_message.index(path)
        clone_paths.pop(index)
        new_path = questionary.path(f"path to be changed:{path}").ask()
        clone_paths.append(new_path)

    message = make_prompt_message(project_folders, git_clone_projects, clone_paths)
    console.print("paths after your changes:")
    console.print(message)
    return clone_paths


def multiple_git_clones(
    project_folders: list, git_clone_projects: list, clone_paths: list
):
    for git_url in git_clone_projects:
        index = git_clone_projects.index(git_url)
        git_progress = make_progress()
        with git_progress:
            git_handler = make_git_handler(git_progress, git_url)
            if clone_paths:
                clone_path = clone_paths[index]
            else:
                clone_path = None
            clone_path = git_clone(
                git_url, progress_handler=git_handler, clone_path=clone_path
            )
            project_folders.append(clone_path)

    return project_folders


def remote_repositories_treatment(
    git_clone_projects: list, project_folders: list, force: bool, prompt_message: str
):
    clone_paths = []

    if force:
        user_input = 1
        console.print(prompt_message)
    else:
        user_input = IntPrompt.ask(
            prompt_message, choices=["1", "2", "3"], default=1, show_choices=False
        )

    if user_input == 2:
        clone_paths = edit_clone_paths(git_clone_projects, project_folders)
        user_input = 1

    if user_input == 3:
        raise KeyboardInterrupt

    if user_input == 1:
        project_folders = multiple_git_clones(
            project_folders, git_clone_projects, clone_paths
        )

    return project_folders


def identify_projects_type(projects: list):
    project_folders = []
    git_clone_projects = []
    for project in projects:
        if Path(project).is_dir():
            project_folders.append(project)

        elif is_git_url(project):
            git_clone_projects.append(project)

        else:
            raise InvalidUrlOrDirectory("Invalid git url or directory")

    return project_folders, git_clone_projects


def make_prompt_message(
    project_folders: list, git_clone_projects: list, clone_paths: list = None
):
    message_list = []
    for git_project in git_clone_projects:
        index = git_clone_projects.index(git_project)
        if clone_paths:
            clone_path = clone_paths[index]
        else:
            clone_path = sets_path(git_project, Path("."), "")
        repo_name = extract_repo_name_from_url(git_project)
        message = f"{repo_name} will be cloned in {clone_path}"
        message += " and will be included in the analysis\n"
        message_list.append(message)

    for project in project_folders:
        message = f"{project} will be included in the analysis\n"
        message_list.append(message)

    prompt_message = "You selected cplighthouse identify-stack analysis:\n"
    prompt_message += f"{''.join(message_list)} "
    prompt_message += "[bold green]1. Confirm / 2. Edit/ 3. Cancel?"

    return prompt_message


@app.command()
def identify_stack(
    verbose: Annotated[bool, typer.Option(help="Show verbose output")] = False,
    json_output: Annotated[str, typer.Option(help=json_help)] = "data.json",
    html_report: html_report_option = None,
    projects: Annotated[List[str], typer.Argument(help=projects_help)] = ...,
    force: Annotated[
        bool,
        typer.Option(
            help="If true, prompt about the git clone projects will be accepted directly"
        ),
    ] = False,
):
    """
    Identify all tech stacks in a folder and extract their metadata
    """
    progress_obj = Progress(console=console, auto_refresh=True)
    managers = [progress_obj]
    # TODO: identify if an item in this projects list is a remote git repo and clone it
    # TODO: project_folders should be a list of paths to all folders
    project_folders, git_clone_projects = identify_projects_type(projects)
    prompt_message = make_prompt_message(project_folders, git_clone_projects)
    if git_clone_projects:
        try:
            project_folders = remote_repositories_treatment(
                git_clone_projects, project_folders, force, prompt_message
            )
        except KeyboardInterrupt as exc:
            console.print("Canceled")
            raise OperationCanceled() from exc

    else:
        console.print(prompt_message)

    stacks = decorated_identify_stacks(
        managers,
        project_folders=project_folders,
        verbose=verbose,
        json_output=json_output,
        html_report=html_report,
    )
    console.print("\n[bold green] Finished!")
    return stacks


@app.command()
def plugins():
    """
    List all available plugins
    """
    empty_options = defaultdict(dict)
    identifier_plugin_factory = IdentifierPluginFactory(empty_options)
    detector_plugin_factory = TCDetectorPluginFactory(empty_options)

    table = get_available_plugins_table()

    for (
        identifier_process_plugin
    ) in identifier_plugin_factory.middleware_manager.plugins:
        add_plugin_to_table("IdentifierProcessPlugin", identifier_process_plugin, table)
    for identifier_plugin in identifier_plugin_factory.plugin_manager.plugins:
        add_plugin_to_table("IdentifierPlugin", identifier_plugin, table)
    for detector_plugin in detector_plugin_factory.plugin_manager.plugins:
        add_plugin_to_table("TCDetectorPlugin", detector_plugin, table)

    console.print(table)
    return table


def add_plugin_to_table(plugin_type, plugin, table):
    empty_description = "empty docstring"
    name = plugin.__class__.__name__
    docstring = plugin.__class__.__doc__ or empty_description
    first_line = docstring.strip().splitlines()[0]
    multiple_spaces_escaped_description = " ".join(first_line.split())
    table.add_row(plugin_type, name, multiple_spaces_escaped_description)


def get_available_plugins_table():
    table = Table(title="Available Plugins")
    table.add_column("Type", style="cyan", no_wrap=True)
    table.add_column("Name", style="magenta")
    table.add_column("Description", style="green")
    return table


detect_tcs_projects_help = (
    "Projects to scan for technical challenges, must be folder paths"
)


def decorated_detect_tcs(managers, **kwargs):
    options = defaultdict(dict)
    options.update(kwargs)
    project_report_list = detect_technical_challenges(managers, options)
    return project_report_list


tc_detection_json_output_option = typer.Option(
    "cplighthouse_tc_data.json", help="Write output to a JSON file"
)

verbose_option = typer.Option(False, help="Be verbose at console output")


@app.command()
def detect_tcs(
    projects: Annotated[List[str], typer.Argument(help=detect_tcs_projects_help)] = ...,
    json_output: Optional[str] = tc_detection_json_output_option,
    verbose: Optional[bool] = verbose_option,
):
    """
    Detect all TCs for all projects in every supported stack
    """
    progress_obj = Progress(console=console, auto_refresh=True)
    managers = [progress_obj]

    stacks = []
    for folder in projects:
        stacks.extend(decorated_identify_stacks(managers, folder=folder))

    project_reports = decorated_detect_tcs(
        managers,
        projects=stacks,
        json_output=json_output,
    )
    console.print("\n[bold green] Technical Challenges detection finished!")
    if verbose:
        console.print(project_reports)
    return project_reports


if __name__ == "__main__":
    app()
