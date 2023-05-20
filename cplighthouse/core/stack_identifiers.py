from abc import ABC, abstractmethod
from collections import defaultdict
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import ContextManager, List, Set


@dataclass(frozen=True, eq=True)
class Dependency:
    name: str
    version: str

    @classmethod
    def list_factory_from_dict(cls, dependencies_dict: dict) -> List["Dependency"]:
        dependencies = []
        for dependency_name, dependency_version in dependencies_dict.items():
            dependency = cls(name=dependency_name, version=dependency_version)
            dependencies.append(dependency)
        return dependencies

    @classmethod
    def set_factory_from_dict(cls, dependencies_dict: dict) -> Set["Dependency"]:
        dependencies = cls.list_factory_from_dict(dependencies_dict)
        dependencies_set = set(dependencies)
        return dependencies_set


@dataclass
class ProjectMetadata:
    type: str
    name: str
    path: Path
    dependencies: List[Dependency]
    source_files: List[Path]

    def to_dict(self):
        return asdict(self)

    @staticmethod
    def list_to_dict(project_list: List["ProjectMetadata"]) -> dict:
        projects_dict = defaultdict(list)
        for project in project_list:
            projects_dict[project.type].append(project.to_dict())
        return projects_dict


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
        self,
        project: ProjectMetadata,
        context_manager_obj: ContextManager,
        resources: dict,
    ):
        """
        Callback function that is called when a project has been identified
        @param project:
        @param context_manager_obj:
        @param resources:
        @return:
        """


class IdentifierPlugin(ABC):
    """
    Abstract class that implements the base logic to plugins that identify a specific
    technology stack. Plugins must provide implementation for
    """

    def __init__(self, dispatcher):
        """
        Constructor that receives a MiddlewareDispatcher object
        @param dispatcher:
        @return:
        """
        self.dispatcher = dispatcher

    @property
    def project_type(self) -> str:
        """
        This property is a textual representation of the name of
        the stack to be identified. It can be used to identify the
        stack by the middlewares.
        @return: the name of the stack to be identified
        """
        error_msg = (
            "IdentifierPlugin subclasses must implement "
            "get_project_type() to return a non-empty string"
        )
        project_str = self.get_project_type()
        if not project_str or not isinstance(project_str, str):
            raise ValueError(error_msg)
        return project_str

    @abstractmethod
    def get_project_type(self) -> str:
        """
        Implementation must return a non-empty string that represents the name of the
        stack to be identified
        @return:
        """

    @abstractmethod
    def identify_specific_stack(self, folder: str) -> List[ProjectMetadata]:
        """
        Identify a specific technology stack on a given folder and its subfolders.
        Implementation should identify all the projects of the specific stack on the
        given folder. It is expected that it will also scan all the subfolders.
        It should return a list of dictionaries, where each dictionary represents a
        project and its metadata.
        @param folder:
        @return:
        """

    def identify_stack(self, folder: str) -> List[ProjectMetadata]:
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

    def identify_stack_and_cache(self, folder: str, projects_dict: defaultdict):
        projects_list = self.identify_stack(folder)
        if projects_list:
            projects_dict[self.project_type].extend(projects_list)
