from abc import ABC, abstractmethod
from typing import ContextManager


class IdentificationProcessPlugin(ABC):
    @abstractmethod
    def process_started(self, manager_obj: ContextManager, resources: dict):
        """
        Callback function that is called when the identification process starts
        @param manager_obj:
        @param resources:
        @return:
        """

    @abstractmethod
    def process_ended(self, manager_obj: ContextManager, resources: dict):
        """
        Callback function that is called when the identification process ends
        @param manager_obj:
        @param resources:
        @return:
        """

    @abstractmethod
    def stack_identification_started(
        self,
        identifier_function,
        context_manager_obj: ContextManager,
        resources: dict,
    ):
        """
        Callback function that is called when the identification
        process starts for a specific tech stack
        @param identifier_function:
        @param context_manager_obj:
        @param resources:
        @return:
        """

    @abstractmethod
    def stack_identification_ended(
        self,
        identifier_function,
        context_manager_obj: ContextManager,
        resources: dict,
    ):
        """
        Callback function that is called when the identification
        process ends for a specific tech stack
        @param identifier_function:
        @param context_manager_obj:
        @param resources:
        @return:
        """

    @abstractmethod
    def project_identified(
        self, project, context_manager_obj: ContextManager, resources: dict
    ):
        """
        Callback function that is called when a project has been identified
        @param project:
        @param context_manager_obj:
        @param resources:
        @return:
        """
