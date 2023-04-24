from abc import ABC, abstractmethod
from typing import ContextManager

from rich.progress import Progress


class TechStackIdentifierMiddleware(ABC):
    @abstractmethod
    def process_started(self, manager_obj: ContextManager, callback_resources: dict):
        """
        Callback function that is called when the identification process starts
        @param manager_obj:
        @param callback_resources:
        @return:
        """

    @abstractmethod
    def process_ended(self, manager_obj: ContextManager, callback_resources: dict):
        """
        Callback function that is called when the identification process ends
        @param manager_obj:
        @param callback_resources:
        @return:
        """

    @abstractmethod
    def stack_identification_started(
        self,
        context_manager_obj: ContextManager,
        identifier_function,
        callback_resources: dict,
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
    def stack_identification_ended(
        self,
        context_manager_obj: ContextManager,
        identifier_function,
        callback_resources: dict,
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
    def project_identified(
        self, context_manager_obj: ContextManager, project, callback_resources: dict
    ):
        """
        Callback function that is called when a project has been identified
        @param context_manager_obj:
        @param project:
        @param callback_resources:
        @return:
        """


class SimpleTechStackIdentifier(TechStackIdentifierMiddleware):
    def process_started(self, manager_obj: ContextManager, callback_resources: dict):
        """
        Default implementation that doesn't process anything
        @param manager_obj:
        @param callback_resources:
        @return:
        """

    def process_ended(self, manager_obj: ContextManager, callback_resources: dict):
        """
        Default implementation that doesn't process anything
        @param manager_obj:
        @param callback_resources:
        @return:
        """

    def stack_identification_started(
        self,
        context_manager_obj: ContextManager,
        identifier_function,
        callback_resources: dict,
    ):
        """
        Default implementation that doesn't process anything
        @param context_manager_obj:
        @param identifier_function:
        @param callback_resources:
        @return:
        """

    def stack_identification_ended(
        self,
        context_manager_obj: ContextManager,
        identifier_function,
        callback_resources: dict,
    ):
        """
        Default implementation that doesn't process anything
        @param context_manager_obj:
        @param identifier_function:
        @param callback_resources:
        @return:
        """

    def project_identified(
        self, context_manager_obj: ContextManager, project, callback_resources: dict
    ):
        """
        Default implementation that doesn't process anything
        @param context_manager_obj:
        @param project:
        @param callback_resources:
        @return:
        """


class ConsoleTracker(TechStackIdentifierMiddleware):
    def process_started(
        self, manager_obj: Progress = None, callback_resources: dict = None
    ):
        if manager_obj is not None and callback_resources is not None:
            task_str = "[green]Tech Stack identification"
            start_task = manager_obj.add_task(task_str, total=None)
            callback_resources["stack_identification_started_task"][
                "start"
            ] = start_task

    def process_ended(
        self, manager_obj: Progress = None, callback_resources: dict = None
    ):
        if manager_obj is not None and callback_resources is not None:
            start_task = callback_resources["stack_identification_started_task"][
                "start"
            ]
            manager_obj.update(start_task, completed=1.0)

    def stack_identification_started(
        self,
        context_manager_obj: Progress = None,
        identifier_function=None,
        callback_resources: dict = None,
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

    def stack_identification_ended(
        self,
        context_manager_obj: Progress = None,
        identifier_function=None,
        callback_resources: dict = None,
    ):
        task_key = "unidentified_stack"
        if context_manager_obj is not None and callback_resources is not None:
            if identifier_function is not None:
                task_key = identifier_function.project_type
            processing_stacks_task = callback_resources[
                "stack_identification_started_task"
            ][task_key]
            context_manager_obj.update(processing_stacks_task, completed=100.0)

    def project_identified(
        self,
        context_manager_obj: Progress = None,
        project=None,
        callback_resources: dict = None,
    ):
        if all((context_manager_obj, project, callback_resources)):
            project_type = project["type"]
            processing_stacks_task = callback_resources[
                "stack_identification_started_task"
            ][project_type]
            context_manager_obj.update(processing_stacks_task, advance=1.0)
