from typing import Generator

from rich.progress import Progress

from cplighthouse.core.abstract_layer import ProjectMetadata, Resource
from cplighthouse.core.plugins.base import Plugin
from cplighthouse.core.plugins.stack_identifiers import (
    IdentificationProcessPlugin,
    IdentifierPlugin,
)


class ConsoleTracker(IdentificationProcessPlugin):
    """Tracks the progress of the stack identification process and displays it in the console"""

    def _get_progress_managers(
        self, resource: Resource
    ) -> Generator[Progress, None, None]:
        for manager in resource.context_managers:
            if isinstance(manager, Progress):
                yield manager

    def process_started(self, resource: Resource):
        resource.add_pulsing_task(message="Tech Stack identification", style="green")

    def process_ended(self, resource: Resource):
        resource.complete_pulsing_tasks()

    def plugin_started(self, plugin: Plugin, resource: Resource):
        for manager in self._get_progress_managers(resource):
            task_key = plugin.plugin_name
            task_str = f"[green]Processing {task_key}"

            processing_stacks_task = manager.add_task(task_str, total=None)
            tracker_resources = resource.cache[self.plugin_name]
            tracker_resources[task_key] = processing_stacks_task

    def plugin_ended(self, plugin: Plugin, resource: Resource):
        for manager in self._get_progress_managers(resource):
            task_key = plugin.plugin_name
            tracker_resources = resource.cache[self.plugin_name]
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
            tracker_resources = resource.cache[self.plugin_name]
            processing_stacks_task = tracker_resources[project_type]
            manager.update(processing_stacks_task, advance=1.0)
