import json
from dataclasses import dataclass, field

from rich.progress import Progress
from rich.table import Table

from cplighthouse.core.stack_identifiers import (
    IdentifierPlugin,
    ProjectMetadata,
    Resource,
    SimpleIdentificationProcessPlugin,
)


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
        cache: dict = resource.cache[self.name]
        project_metadata_list = cache.get("list")
        if project_metadata_list:
            project_metadata_dict = ProjectMetadata.list_to_dict(project_metadata_list)
            self._print_table(project_metadata_dict, resource)
            self._write_json_output(project_metadata_dict, resource)
        else:
            for manager in resource.context_managers:
                if isinstance(manager, Progress):
                    manager.console.print("[bold blue]No projects found![/bold blue]")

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
            for manager in resource.context_managers:
                if isinstance(manager, Progress):
                    manager.print(json_msg)
