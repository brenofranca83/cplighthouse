from abc import ABC, abstractmethod
from typing import ContextManager
from typing import ContextManager, List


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


class IdentifierPlugin(ABC):
    def __init__(self, dispatcher):
        """
        Constructor that receives a MiddlewareDispatcher object
        @param dispatcher:
        @return:
        """
        self.dispatcher = dispatcher

    @property
    @abstractmethod
    def project_type(self) -> str:
        """
        This property is a textual representation of the name of
        the stack to be identified - derived classes must implement
        it using property decorator
        @return: the name of the stack to be identified
        """

    @abstractmethod
    def identify_specific_stack(self, folder: str) -> List[dict]:
        """
        Identify a specific technology stack on a given folder and its subfolders
        @param folder:
        @return:
        """

    def identify_stack(self, folder: str) -> List[dict]:
        """
        Identify a specific technology stack on a given folder and its subfolders
        @param folder:
        @return:
        """
        projects_list = []
        for project in self.identify_specific_stack(folder):
            projects_list.append(project)
            self.dispatcher.project_identified(project)
        return projects_list
