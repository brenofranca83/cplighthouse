from collections import defaultdict
from pathlib import Path
from typing import Annotated, ContextManager, List, Optional

import typer
from pathvalidate import ValidationError, validate_filepath
from rich.console import Console
from rich.progress import Progress
from rich.table import Table

from cplighthouse.__init__ import __version__
from cplighthouse.core.abstract_layer import ProjectMetadata
from cplighthouse.core.detector import detect_technical_challenges, identify_stacks
from cplighthouse.core.managers import IdentifierPluginFactory, TCDetectorPluginFactory

from .git_parameter import (
    GitProgressHandler,
    extract_repo_name_from_url,
    git_clone,
    make_progress,
)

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


@app.command()
def identify_stack(
    verbose: Annotated[bool, typer.Option(help="Show verbose output")] = False,
    json_output: Annotated[str, typer.Option(help=json_help)] = "data.json",
    git_url: Annotated[str, typer.Option(help=git_help)] = None,  # TODO: remove it
    html_report: html_report_option = None,
    projects: Annotated[List[str], typer.Argument(help=projects_help)] = ...,
):
    """
    Identify all tech stacks in a folder and extract their metadata
    """
    progress_obj = Progress(console=console, auto_refresh=True)
    managers = [progress_obj]
    [folder] = projects
    # TODO: remove this git_url condition, the projects should be scanned for git urls
    # local folders in this list should remain intact
    # git urls should be cloned to a local folder using the project name
    # finally, the project_folders list with all projects should be analyzed
    if git_url:
        progress_git_url = make_progress()
        with progress_git_url:
            repo_name = extract_repo_name_from_url(git_url)
            task_id = progress_git_url.add_task(f"[cyan]Cloning {repo_name}", total=100)
            git_handler = GitProgressHandler(task_id, progress_git_url)
            cloning_result = git_clone(git_url, folder, progress_handler=git_handler)

        console.print(cloning_result)

    # TODO: change it to a list of project folders after the cloning
    project_folders = projects
    stacks = decorated_identify_stacks(
        managers,
        project_folders=project_folders,
        verbose=verbose,
        json_output=json_output,
        git_url=git_url,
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
