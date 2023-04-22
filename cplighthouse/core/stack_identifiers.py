from abc import ABC, abstractmethod
from typing import ContextManager

from rich.progress import Progress


class TechStackIdentifierMiddleware(ABC):
    @abstractmethod
    def callback_start(self, manager_obj: ContextManager, callback_resources):
        """
        Callback function that is called when the identification process starts
        @param manager_obj:
        @param callback_resources:
        @return:
        """

    @abstractmethod
    def callback_end(self, manager_obj: ContextManager, callback_resources):
        """
        Callback function that is called when the identification process ends
        @param manager_obj:
        @param callback_resources:
        @return:
        """

    @abstractmethod
    def callback_stack_identification_start(
        self,
        context_manager_obj: ContextManager,
        identifier_function,
        callback_resources,
    ):
        """
        Callback function that is called when the identification
        process starts for a specific tech stack
        @param context_manager_obj:
        @param identifier_function:
        @param callback_resources:
        @return:
        """

    @abstractmethod
    def callback_stack_identification_end(
        self,
        context_manager_obj: ContextManager,
        identifier_function,
        callback_resources,
    ):
        """
        Callback function that is called when the identification
        process ends for a specific tech stack
        @param context_manager_obj:
        @param identifier_function:
        @param callback_resources:
        @return:
        """

    @abstractmethod
    def callback_project_identified(
        self, context_manager_obj: ContextManager, project, callback_resources
    ):
        """
        Callback function that is called when a project has been identified
        @param context_manager_obj:
        @param project:
        @param callback_resources:
        @return:
        """


class SimpleTechStackIdentifier(TechStackIdentifierMiddleware):
    def callback_start(self, manager_obj: ContextManager, callback_resources):
        """
        Default implementation that doesn't process anything
        @param manager_obj:
        @param callback_resources:
        @return:
        """

    def callback_end(self, manager_obj: ContextManager, callback_resources):
        """
        Default implementation that doesn't process anything
        @param manager_obj:
        @param callback_resources:
        @return:
        """

    def callback_stack_identification_start(
        self,
        context_manager_obj: ContextManager,
        identifier_function,
        callback_resources,
    ):
        """
        Default implementation that doesn't process anything
        @param context_manager_obj:
        @param identifier_function:
        @param callback_resources:
        @return:
        """

    def callback_stack_identification_end(
        self,
        context_manager_obj: ContextManager,
        identifier_function,
        callback_resources,
    ):
        """
        Default implementation that doesn't process anything
        @param context_manager_obj:
        @param identifier_function:
        @param callback_resources:
        @return:
        """

    def callback_project_identified(
        self, context_manager_obj: ContextManager, project, callback_resources
    ):
        """
        Default implementation that doesn't process anything
        @param context_manager_obj:
        @param project:
        @param callback_resources:
        @return:
        """


class ConsoleTracker(TechStackIdentifierMiddleware):
    def callback_start(self, manager_obj: Progress = None, callback_resources=None):
        if manager_obj is not None and callback_resources is not None:
            task_str = "[green]Tech Stack identification"
            start_task = manager_obj.add_task(task_str, total=None)
            callback_resources["stack_identification_started_task"][
                "start"
            ] = start_task

    def callback_end(self, manager_obj: Progress = None, callback_resources=None):
        if manager_obj is not None and callback_resources is not None:
            start_task = callback_resources["stack_identification_started_task"][
                "start"
            ]
            manager_obj.update(start_task, completed=1.0)

    def callback_stack_identification_start(
        self,
        context_manager_obj: Progress = None,
        identifier_function=None,
        callback_resources=None,
    ):
        task_str = "[green]Processing unidentified stack"
        task_key = "unidentified_stack"
        if context_manager_obj is not None and callback_resources is not None:
            if identifier_function is not None:
                task_str = f"[green]Processing {identifier_function.project_type} stack"
                task_key = identifier_function.project_type

            processing_stacks_task = context_manager_obj.add_task(task_str, total=None)

            callback_resources["stack_identification_started_task"][
                task_key
            ] = processing_stacks_task

    def callback_stack_identification_end(
        self,
        context_manager_obj: Progress = None,
        identifier_function=None,
        callback_resources=None,
    ):
        task_key = "unidentified_stack"
        if context_manager_obj is not None and callback_resources is not None:
            if identifier_function is not None:
                task_key = identifier_function.project_type
            processing_stacks_task = callback_resources[
                "stack_identification_started_task"
            ][task_key]
            context_manager_obj.update(processing_stacks_task, completed=100.0)

    def callback_project_identified(
        self,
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
