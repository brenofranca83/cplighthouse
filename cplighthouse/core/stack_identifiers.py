import re
from abc import ABC, abstractmethod
from collections import defaultdict
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import ContextManager, Generator, List, Set


def get_files(
    root_folder: Path,
    file_extensions: List[str],
    forbidden_paths: List[str] = None,
) -> List[Path]:
    """recursively get all files with the given extensions in a folder while avoiding forbidden paths"""
    source_files = []
    if forbidden_paths is None:
        forbidden_paths = []
    for path in root_folder.iterdir():
        if path.is_dir() and path.name.lower() not in forbidden_paths:
            paths = get_files(path, file_extensions, forbidden_paths)
            source_files.extend(paths)
        elif path.is_file() and path.suffix.lstrip(".").lower() in file_extensions:
            source_files.append(path)
    return source_files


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


def compile_file_extensions_regex(file_extensions_list):
    file_extensions = "|".join(file_extensions_list)
    pattern_str = rf"\.({file_extensions})$"
    pattern = re.compile(pattern_str, re.IGNORECASE)
    return pattern


def compile_file_names_regex(file_names_list):
    escaped_filenames = [re.escape(filename) for filename in file_names_list]
    file_names = "|".join(escaped_filenames)
    pattern_str = rf"^({file_names})$"
    pattern = re.compile(pattern_str, re.IGNORECASE)
    return pattern


@dataclass
class ProjectType:
    name: str
    version: str
    source_file_extensions: List[str]
    metadata_file_extensions: List[str] = None
    metadata_file_names: List[str] = None

    def __post_init__(self):
        if bool(self.metadata_file_extensions) == bool(self.metadata_file_names):
            raise ValueError(
                "metadata_file_extensions and metadata_file_names are mutually "
                "exclusive. you must exclusively pick one of them."
            )

        if self.metadata_file_extensions:
            self.metadata_regex = compile_file_extensions_regex(
                self.metadata_file_extensions
            )
        elif self.metadata_file_names:
            self.metadata_regex = compile_file_names_regex(self.metadata_file_names)

        self.source_file_regex = compile_file_extensions_regex(
            self.source_file_extensions
        )

    def get_id(self):
        return f"{self.name} {self.version}"


@dataclass
class ProjectData:
    name: str
    path: Path
    dependencies: List[Dependency]
    source_folders: List[Path]
    source_files: List[Path] = None

    def populate_source_files(
        self, project_type: ProjectType, forbidden_paths: List[str] = None
    ):
        self.source_files = []
        for folder in self.source_folders:
            extensions = project_type.source_file_extensions
            files = get_files(folder, extensions, forbidden_paths)
            self.source_files.extend(files)


@dataclass
class ProjectMetadata:
    project_type: ProjectType
    project_data: ProjectData

    @staticmethod
    def list_to_dict(project_list: List["ProjectMetadata"]) -> dict:
        projects_dict = defaultdict(list)
        for project in project_list:
            data = asdict(project.project_data)
            projects_dict[project.project_type.get_id()].append(data)
        return projects_dict


def flatten(string: str):
    return string.lower().replace("_", "").replace("-", "").replace(" ", "")


class Plugin(ABC):  # noqa: B024
    def __init__(self):
        self.plugin_name = self._get_plugin_name()

    def _get_plugin_name(self):
        base_classes_names = self._get_base_classes_names()
        plugin_name = flatten(self.__class__.__name__)
        for name in base_classes_names:
            plugin_name = plugin_name.replace(name, "")
        return plugin_name

    def _get_base_classes_names(self):
        self_name = flatten(self.__class__.__name__)
        object_name = "object"
        names_to_remove = {self_name, object_name}
        classes_names = [
            flatten(cls.__name__)
            for cls in self.__class__.__mro__
            if flatten(cls.__name__) not in names_to_remove
        ]
        return classes_names


class IdentifierPlugin(Plugin):
    """
    Abstract class that implements the base logic to plugins that identify a specific
    technology stack. Plugins must provide implementation for
    """

    @staticmethod
    @abstractmethod
    def get_project_type() -> ProjectType:
        """
        Returns the project type that the plugin identifies
        @return:
        """

    @abstractmethod
    def identify_specific_stack(
        self, folder: str
    ) -> Generator[ProjectData, None, None]:
        """
        Identify a specific technology stack on a given folder and its subfolders.
        Implementation should identify all the projects of the specific stack on the
        given folder. It is expected that it will also scan all the subfolders.
        It should return a list of dictionaries, where each dictionary represents a
        project and its data.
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
        for metadata in self.identify_stack_metadata(folder):
            projects_list.append(metadata)
        return projects_list

    def identify_stack_metadata(
        self, folder: str
    ) -> Generator[ProjectMetadata, None, None]:
        for project in self.identify_specific_stack(folder):
            project_type = self.get_project_type()
            metadata = ProjectMetadata(project_type=project_type, project_data=project)
            yield metadata


class IdentificationProcessPlugin(Plugin):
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
        plugin: IdentifierPlugin,
        context_manager_obj: ContextManager,
        resources: dict,
    ):
        """
        Callback function that is called when the identification
        process starts for a specific tech stack
        @param plugin:
        @param context_manager_obj:
        @param resources:
        @return:
        """

    @abstractmethod
    def stack_identification_ended(
        self,
        plugin: IdentifierPlugin,
        context_manager_obj: ContextManager,
        resources: dict,
    ):
        """
        Callback function that is called when the identification
        process ends for a specific tech stack
        @param plugin:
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


class BuildInfoProvider(ABC):
    def get_id(self) -> str:
        if hasattr(self, "path"):
            return str(self.path.parent)
        return ""

    def update_info(self, info: dict):
        info.update(self.get_info())

    @abstractmethod
    def get_info(self) -> dict:
        """
        a dictionary with the information that the plugin wants to provide
        """
