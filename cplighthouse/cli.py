import json
from typing import Optional

import typer
from rich.console import Console
from rich.progress import Progress
from rich.table import Table

from cplighthouse.__init__ import __version__
from cplighthouse.core.detector import identify_stacks
from cplighthouse.core.managers import MiddlewareDispatcher
from cplighthouse.plugins.console_middleware import ConsoleTracker

app = typer.Typer()

console = Console()


def decorated_identify_stacks(
    progress_object: Progress,
    folder: str,
    verbose: bool = False,
    json_output: str | None = None,
) -> dict:
    middleware_dispatcher = MiddlewareDispatcher(
        progress_object, [ConsoleTracker()] if verbose else []
    )
    stacks_dict = identify_stacks(folder, middleware_dispatcher)
    process_parameters(progress_object, stacks_dict, verbose, json_output)
    return stacks_dict


def process_parameters(progress_object, stacks_dict, verbose, json_output):
    if verbose:
        print_table(progress_object, stacks_dict)
    if json_output:
        write_json_output(stacks_dict, json_output)


def write_json_output(stacks_dict, json_path):
    with open(json_path, "w", encoding="UTF-8") as json_file:
        json.dump(stacks_dict, json_file, default=str, indent=4)


def print_table(progress_object, object_dict):
    for key, value_list in object_dict.items():
        table = Table(show_header=True, header_style="bold")
        table.add_column(f"Project Index {key}", justify="left")
        for row in value_list:
            table.add_row(row["name"])
        progress_object.console.print(table)


@app.command()
def version():
    console.print(f"Version [bold green]{__version__}[/bold green]")


folder_argument = typer.Argument(..., help="Folder to scan for tech stacks")
verbose_option = typer.Option(False, help="Show verbose output")
json_output_option = typer.Option(None, help="Write output to a JSON file")


@app.command()
def identify_stack(
    folder: str = folder_argument,
    verbose: Optional[bool] = verbose_option,
    json_output: Optional[str] = json_output_option,
):
    """
    Identify all tech stacks in a folder and extract their metadata
    """
    progress_obj = Progress(console=console, auto_refresh=True)
    stacks = decorated_identify_stacks(progress_obj, folder, verbose, json_output)
    progress_obj.console.print("\n[bold green] Finished!")
    return stacks


if __name__ == "__main__":
    app()
