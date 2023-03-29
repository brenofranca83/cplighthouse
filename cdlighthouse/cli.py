from collections import defaultdict

import typer
from rich.console import Console
from rich.progress import Progress
from rich.table import Table

from cdlighthouse.__init__ import __version__
from cdlighthouse.detector import detect_csproj

app = typer.Typer()

console = Console()


def decorated_get_stack_identifiers():
    return [detect_csproj]


def decorated_identify_stacks(
    progress_object: Progress, folder: str, verbose: bool = False
) -> dict:
    stack_identifiers = decorated_get_stack_identifiers()
    count_stack_identifiers = len(stack_identifiers)
    stacks_dict = defaultdict(list)
    with progress_object as progress:
        task_all_stacks = progress_object.add_task(
            "[green]Processing stacks...", total=1 / count_stack_identifiers
        )
        for identifier_function in stack_identifiers:
            stack_objects = identifier_function(folder)
            count_stack_objects = len(stack_objects)
            if verbose:
                task_for_stack_objects = progress_object.add_task(
                    f"[green]Processing {identifier_function.__name__}...",
                    total=1 / count_stack_objects,
                )
            for stack in stack_objects:
                stack_type = stack["type"]
                stack_path = str(stack["path"])
                stacks_dict[stack_type].append(stack_path)
                if verbose:
                    progress_object.update(
                        task_for_stack_objects, advance=1 / count_stack_objects
                    )
            progress.console.print(
                f"\n[bold green]Processed {count_stack_identifiers} stacks! "
                f"Just finished {identifier_function.__name__}[/bold green]"
            )
            progress_object.update(task_all_stacks, advance=1 / count_stack_identifiers)
    if verbose:
        print_table(progress_object, stacks_dict)
    return stacks_dict


def print_table(progress_object, object_dict):
    for key, value_list in object_dict.items():
        table = Table(show_header=True, header_style="bold")
        table.add_column(f"Project Index {key}", justify="left")
        for row in value_list:
            table.add_row(str(row))
        progress_object.console.print(table)


@app.command()
def version():
    console.print(f"Version [bold green]{__version__}[/bold green]")


@app.command()
def identify_stack(folder: str, verbose: bool = False):
    progress_obj = Progress(console=console, auto_refresh=True)
    decorated_identify_stacks(progress_obj, folder, verbose)
    progress_obj.console.print("\n[bold green] Finished!")


if __name__ == "__main__":
    app()
