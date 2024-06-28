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
        resource.add_pulsing_task(
            key=self.plugin_name,
            message="Tech Stack identification",
            style="green",
        )

    def process_ended(self, resource: Resource):
        resource.complete_pulsing_tasks(key=self.plugin_name)

    def plugin_started(self, plugin: Plugin, resource: Resource):
        middleware_name = self.plugin_name
        plugin_name = plugin.get_plugin_name()
        resource.add_pulsing_task(
            key=middleware_name + plugin_name,
            message=f"Processing {plugin}",
            style="green",
        )

    def plugin_ended(self, plugin: Plugin, resource: Resource):
        middleware_name = self.plugin_name
        plugin_name = plugin.get_plugin_name()
        resource.complete_pulsing_tasks(middleware_name + plugin_name)

    def project_identified(
        self,
        plugin: IdentifierPlugin,
        project: ProjectMetadata,
        resource: Resource,
    ):
        middleware_name = self.plugin_name
        plugin_name = plugin.get_plugin_name()
        resource.increment_task(key=middleware_name + plugin_name)
