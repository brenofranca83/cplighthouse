from dataclasses import dataclass, field

from rich.progress import Progress

from cplighthouse.core.stack_identifiers import (
    IdentificationProcessPlugin,
    IdentifierPlugin,
    ProjectMetadata,
    ProjectType,
)


@dataclass
class ConsoleTracker(IdentificationProcessPlugin):
    name: str = field(init=False, default="ConsoleTracker")

    def process_started(self, manager_obj: Progress, resources: dict):
        if isinstance(manager_obj, Progress):
            task_str = "[green]Tech Stack identification"
            start_task = manager_obj.add_task(task_str, total=None)
            tracker_resources = resources[self.name]
            tracker_resources["start"] = start_task

    def process_ended(self, manager_obj: Progress, resources: dict):
        if isinstance(manager_obj, Progress):
            tracker_resources = resources[self.name]
            start_task = tracker_resources["start"]
            manager_obj.update(start_task, completed=1.0)

    def stack_identification_started(
        self,
        plugin: IdentifierPlugin,
        context_manager_obj: Progress,
        resources: dict,
    ):
        if isinstance(context_manager_obj, Progress):
            plugin_type: ProjectType = plugin.get_project_type()
            task_key = plugin_type.name
            task_str = f"[green]Processing {task_key} stack"

            processing_stacks_task = context_manager_obj.add_task(task_str, total=None)
            tracker_resources = resources[self.name]
            tracker_resources[task_key] = processing_stacks_task

    def stack_identification_ended(
        self,
        plugin: IdentifierPlugin,
        context_manager_obj: Progress,
        resources: dict,
    ):
        if isinstance(context_manager_obj, Progress):
            plugin_type: ProjectType = plugin.get_project_type()
            task_key = plugin_type.name
            tracker_resources = resources[self.name]
            processing_stacks_task = tracker_resources[task_key]
            context_manager_obj.update(processing_stacks_task, completed=100.0)

    def project_identified(
        self,
        project: ProjectMetadata,
        context_manager_obj: Progress,
        resources: dict,
    ):
        if isinstance(context_manager_obj, Progress):
            project_type = project.project_type.name
            tracker_resources = resources[self.name]
            processing_stacks_task = tracker_resources[project_type]
            context_manager_obj.update(processing_stacks_task, advance=1.0)
