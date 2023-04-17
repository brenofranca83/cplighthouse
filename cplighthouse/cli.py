import json
from collections import defaultdict

import typer
from rich.console import Console
from rich.progress import Progress
from rich.table import Table

from cplighthouse.__init__ import __version__
from cplighthouse.detector import identify_stacks

app = typer.Typer()

console = Console()


def decorated_identify_stacks(
    progress_object: Progress,
    folder: str,
    verbose: bool = False,
    json_output: bool = False,
) -> dict:
    def callback_stack_identification_start(
        context_manager_obj: Progress = None,
        identifier_function=None,
        callback_resources=None,
    ):
        if context_manager_obj is not None and callback_resources is not None:
            if identifier_function is not None:
                task_str = f"[green]Processing {identifier_function.project_type} stack"
                task_key = identifier_function.project_type
            else:
                task_str = "[green]Processing unidentified stack"
                task_key = "unidentified_stack"

            processing_stacks_task = context_manager_obj.add_task(task_str, total=None)

            callback_resources["stack_identification_started_task"][
                task_key
            ] = processing_stacks_task

    def callback_stack_identification_end(
        context_manager_obj: Progress = None,
        identifier_function=None,
        callback_resources=None,
    ):
        if context_manager_obj is not None and callback_resources is not None:
            if identifier_function is not None:
                task_key = identifier_function.project_type
            else:
                task_key = "unidentified_stack"
            processing_stacks_task = callback_resources[
                "stack_identification_started_task"
            ][task_key]
            context_manager_obj.update(processing_stacks_task, completed=100.0)

    def callback_project_identification_start(
        context_manager_obj: Progress = None,
        project=None,
        callback_resources=None,
    ):
        if all((context_manager_obj, project, callback_resources)):
            project_type = project["type"]
            processing_stacks_task = callback_resources[
                "stack_identification_started_task"
            ][project_type]
            context_manager_obj.update(processing_stacks_task, advance=1.0)

    def callback_start(manager_obj: Progress = None, callback_resources=None):
        if manager_obj is not None and callback_resources is not None:
            task_str = "[green]Tech Stack identification"
            start_task = manager_obj.add_task(task_str, total=None)
            callback_resources["stack_identification_started_task"][
                "start"
            ] = start_task

    def callback_end(manager_obj: Progress = None, callback_resources=None):
        if manager_obj is not None and callback_resources is not None:
            start_task = callback_resources["stack_identification_started_task"][
                "start"
            ]
            manager_obj.update(start_task, completed=1.0)

    if verbose:
        callbacks = (
            callback_stack_identification_start,
            callback_stack_identification_end,
            callback_project_identification_start,
            callback_start,
            callback_end,
        )
    else:
        callbacks = (
            None,
            None,
            None,
            None,
            None,
        )
    callback_resources = defaultdict(dict)
    stacks_dict = identify_stacks(
        folder, progress_object, callbacks, callback_resources
    )
    process_parameters(json_output, progress_object, stacks_dict, verbose)
    return stacks_dict


def process_parameters(json_output, progress_object, stacks_dict, verbose):
    if verbose:
        print_table(progress_object, stacks_dict)
    if json_output:
        write_json_output(stacks_dict)


def write_json_output(stacks_dict):
    json_path = "data.json"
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


@app.command()
def identify_stack(folder: str, verbose: bool = False, json_output: bool = False):
    progress_obj = Progress(console=console, auto_refresh=True)
    decorated_identify_stacks(progress_obj, folder, verbose, json_output)
    progress_obj.console.print("\n[bold green] Finished!")


if __name__ == "__main__":
    app()
