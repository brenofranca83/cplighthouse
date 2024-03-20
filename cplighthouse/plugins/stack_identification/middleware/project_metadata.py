import json
from dataclasses import dataclass, field
from pathlib import Path

from rich.progress import Progress
from rich.table import Table

from cplighthouse.core.abstract_layer import ProjectMetadata, Resource
from cplighthouse.core.plugins.stack_identifiers import (
    IdentifierPlugin,
    SimpleIdentificationProcessPlugin,
)
from cplighthouse.jinja.jinja import creating_report


@dataclass
class ProjectMetadataTracker(SimpleIdentificationProcessPlugin):
    """Tracks all the project metadata objects that are identified and saves\
    them to a JSON file
    """

    name: str = field(init=False, default="ProjectMetadataTracker")

    def project_identified(
        self,
        plugin: IdentifierPlugin,
        project: ProjectMetadata,
        resource: Resource,
    ):
        cache: dict = resource.cache[self.name]
        if cache.get("list"):
            cache["list"].append(project)
        else:
            cache["list"] = [project]

    def process_ended(self, resource: Resource):
        project_metadata_dict = resource.get_project_metadata_dict(self.name)
        if project_metadata_dict:
            self._print_table(project_metadata_dict, resource)
            self._write_json_output(project_metadata_dict, resource)
        else:
            resource.print_message_in_console(
                "[bold blue]No projects found![/bold blue]"
            )

    def _print_table(self, object_dict, resource: Resource):
        for manager in resource.context_managers:
            if isinstance(manager, Progress):
                for key, value_list in object_dict.items():
                    table = Table(show_header=True, header_style="bold")
                    table.add_column(f"Project Index {key}", justify="left")
                    for row in value_list:
                        table.add_row(row["name"])
                    manager.console.print(table)

    def _write_json_output(self, stacks_dict, resource: Resource):
        json_output = resource.options["json_output"]
        json_msg = f"Writing JSON output to [bold green]{json_output}[/bold green]"
        if json_output:
            with open(json_output, "w", encoding="UTF-8") as json_file:
                json.dump(stacks_dict, json_file, default=str, indent=4)
            resource.print_message(json_msg)


@dataclass
class HtmlReportOutput(SimpleIdentificationProcessPlugin):
    name: str = field(init=False, default="ProjectMetadataTracker")

    def process_ended(self, resource: Resource):
        html_report_file_str = resource.options["html_report"]
        if html_report_file_str:
            html_report_file_path = Path(html_report_file_str)
            project_metadata_dict = resource.get_project_metadata_dict(self.name)
            if project_metadata_dict:
                html_msg = "Writing Html Report to [bold green]"
                html_msg += f"{html_report_file_path}[/bold green]"
                creating_report(project_metadata_dict, html_report_file_path)
                resource.print_message(html_msg)
            else:
                html_msg_without_projects = "[bold blue]No projects found![/bold blue]"
                html_msg_without_projects += (
                    "[bold blue] Therefore, the html report was not created[/bold blue]"
                )
                resource.print_message(html_msg_without_projects)
