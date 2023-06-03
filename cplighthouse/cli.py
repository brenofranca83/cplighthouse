from collections import defaultdict
from typing import ContextManager, List, Optional

import typer
from rich.console import Console
from rich.progress import Progress

from cplighthouse.__init__ import __version__
from cplighthouse.core.detector import identify_stacks
from cplighthouse.core.stack_identifiers import ProjectMetadata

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


folder_argument = typer.Argument(..., help="Folder to scan for tech stacks")
verbose_option = typer.Option(False, help="Show verbose output")
json_output_option = typer.Option("data.json", help="Write output to a JSON file")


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
    managers = [progress_obj]
    stacks = decorated_identify_stacks(
        managers, folder=folder, verbose=verbose, json_output=json_output
    )
    progress_obj.console.print("\n[bold green] Finished!")
    return stacks


if __name__ == "__main__":
    app()
