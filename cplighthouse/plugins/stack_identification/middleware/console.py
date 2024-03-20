from dataclasses import dataclass, field
from typing import Generator

from rich.progress import Progress

from cplighthouse.core.abstract_layer import ProjectMetadata, ProjectType, Resource
from cplighthouse.core.plugins.stack_identifiers import (
    IdentificationProcessPlugin,
    IdentifierPlugin,
)


@dataclass
class ConsoleTracker(IdentificationProcessPlugin):
    """Tracks the progress of the stack identification process and displays it in the console"""

    name: str = field(init=False, default="ConsoleTracker")

    def _get_progress_managers(
        self, resource: Resource
    ) -> Generator[Progress, None, None]:
        for manager in resource.context_managers:
            if isinstance(manager, Progress):
                yield manager

    def process_started(self, resource: Resource):
        for manager in self._get_progress_managers(resource):
            task_str = "[green]Tech Stack identification"
            start_task = manager.add_task(task_str, total=None)
            tracker_resources = resource.cache[self.name]
            tracker_resources["start"] = start_task

    def process_ended(self, resource: Resource):
        for manager in self._get_progress_managers(resource):
            tracker_resources = resource.cache[self.name]
            start_task = tracker_resources["start"]
            manager.update(start_task, completed=1.0)

    def stack_identification_started(
        self, plugin: IdentifierPlugin, resource: Resource
    ):
        for manager in self._get_progress_managers(resource):
            plugin_type: ProjectType = plugin.get_project_type()
            task_key = plugin_type.name
            task_str = f"[green]Processing {task_key} stack"

            processing_stacks_task = manager.add_task(task_str, total=None)
            tracker_resources = resource.cache[self.name]
            tracker_resources[task_key] = processing_stacks_task

    def stack_identification_ended(self, plugin: IdentifierPlugin, resource: Resource):
        for manager in self._get_progress_managers(resource):
            plugin_type: ProjectType = plugin.get_project_type()
            task_key = plugin_type.name
            tracker_resources = resource.cache[self.name]
            processing_stacks_task = tracker_resources[task_key]
            manager.update(processing_stacks_task, completed=100.0)

    def project_identified(
        self,
        plugin: IdentifierPlugin,
        project: ProjectMetadata,
        resource: Resource,
    ):
        for manager in self._get_progress_managers(resource):
            project_type = project.project_type.name
            tracker_resources = resource.cache[self.name]
            processing_stacks_task = tracker_resources[project_type]
            manager.update(processing_stacks_task, advance=1.0)
