from collections import defaultdict
from dataclasses import dataclass, field
from functools import partial
from pathlib import Path
from typing import ContextManager, Dict, Generator, List, Set, Union

from cplighthouse.core.finders import get_paths_generator
from cplighthouse.core.message_handlers import ResourceMessageHandler
from cplighthouse.core.technical_challenges import Challenge, Location

from .dataclasses_override import asdict
from .exceptions import CPLightHouseException

default_dict_of_dicts = partial(defaultdict, dict)


@dataclass
class Resource:
    context_managers: List[ContextManager]
    options: defaultdict
    cache: defaultdict = field(init=False, default_factory=default_dict_of_dicts)
    context_manager_objects: List[ContextManager] = field(init=False)

    def __enter__(self):
        self.context_manager_objects = [
            manager.__enter__() for manager in self.context_managers
        ]
        self.message_handler = ResourceMessageHandler(self.context_manager_objects)
        return self

    def __exit__(self, *args):
        for manager in self.context_managers:
            manager.__exit__(*args)

    def get_project_metadata_dict(self, name_of_project_metadata_tracker: str):
        cache = self.cache[name_of_project_metadata_tracker]
        project_metadata_list = cache.get("list")
        if project_metadata_list:
            project_metadata_dict = ProjectMetadata.list_to_dict(project_metadata_list)
            return project_metadata_dict

        return None

    def print_message(self, message_to_print, style: str | None = None):
        self.message_handler.print(message_to_print, style)

    def add_pulsing_task(self, key: str, message: str, style: str | None = None):
        self.cache[key] = self.message_handler.add_pulsing_tasks(message, style)

    def increment_task(self, key: str):
        tasks = self.cache[key]
        self.message_handler.increment_tasks(tasks)

    def complete_pulsing_tasks(self, key: str):
        pulsing_tasks = self.cache[key]
        self.message_handler.complete_pulsing_tasks(pulsing_tasks)


@dataclass(frozen=True, eq=True)
class Dependency:
    """It represents a single dependency of a project.

    A Project Dependency could be another project, a library, a tool, anything
    really. You can easily create a list of dependencies from a single dictionary.
    This is by design because many build systems store project metadata info like
    dependencies in a file such as a xml, json, or something else.

    It is designed to be easy enough to identify whatever metadata your project has
    and create a dictionary where the dependency name is the key and the value is
    its version.

    Attributes:
        name (str): The name of the dependency
        version (str): The version of the dependency

    Examples:
        >>> foo = Dependency(name="foo", version="1.0.0")
        >>> foo
        Dependency(name='foo', version='1.0.0')
        >>> from dataclasses import asdict
        >>> asdict(foo)
        {'name': 'foo', 'version': '1.0.0'}
    """

    name: str
    version: str

    @classmethod
    def list_factory_from_dict(cls, dependencies_dict: dict) -> List["Dependency"]:
        """
        Creates a list of dependencies from a dictionary where the key is the dependency
        name and the value is the dependency version.

        Args:
            dependencies_dict (dict): A dictionary where the key is the dependency name\
            and the value is the dependency version.

        Returns:
            A list of dependencies

        Examples:
            >>> foo = {'name': 'foo', 'version': '1.0.0'}
            >>> bar = {'name': 'bar', 'version': '1.0.0'}
            >>> foo_bar_dict = {'foo': '1.0.0', 'bar': '1.0.0'}
            >>> dependency_list = Dependency.list_factory_from_dict(foo_bar_dict)
            >>> dependency_list == [Dependency(**foo), Dependency(**bar)]
            True
        """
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

    @staticmethod
    def is_solution_absent_from_dependencies(
        solution: str, dependencies: List["Dependency"]
    ) -> bool:
        for dependency in dependencies:
            if solution in dependency.name:
                return False
        return True


@dataclass
class ProjectType:
    """It represents a project type."""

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

    def metadata_path(
        self, folder: Path, forbidden_paths: List[str] = None
    ) -> Generator[Path, None, None]:
        if self.metadata_file_names:
            yield from get_paths_generator(
                folder=folder,
                patterns=self.metadata_file_names,
                exact_name=True,
                forbidden_paths=forbidden_paths,
            )
        else:
            yield from get_paths_generator(
                folder=folder,
                patterns=self.metadata_file_extensions,
                exact_name=False,
                forbidden_paths=forbidden_paths,
            )

    def metadata_path_list(self, folder: Path, forbidden_paths: List[str] = None):
        return list(self.metadata_path(folder, forbidden_paths))

    def source_paths(
        self, folder: Path, forbidden_paths: List[str] = None
    ) -> Generator[Path, None, None]:
        yield from get_paths_generator(
            folder=folder,
            patterns=self.source_file_extensions,
            exact_name=False,
            forbidden_paths=forbidden_paths,
        )

    def source_paths_list(self, folder: Path, forbidden_paths: List[str] = None):
        return list(self.source_paths(folder, forbidden_paths))

    def get_id(self):
        return f"{self.name} {self.version}"


@dataclass
class ProjectData:
    """
    It represents the data of a project.
    """

    name: str
    path: Path
    dependencies: List[Dependency]
    source_folders: List[Path]
    source_files: List[Path] = None

    @classmethod
    def factory(cls, arguments_dict) -> Union["ProjectData", None]:
        try:
            project = cls(**arguments_dict)
            return project
        except TypeError:
            return None

    def populate_source_files(
        self, project_type: ProjectType, forbidden_paths: List[str] = None
    ):
        self.source_files = []
        for folder in self.source_folders:
            for path in project_type.source_paths(folder, forbidden_paths):
                self.source_files.append(path)

    @property
    def id(self):
        return f"{self.name}:{self.path}"


@dataclass
class ProjectMetadata:
    """It represents the metadata of a project."""

    project_type: ProjectType
    project_data: ProjectData

    @staticmethod
    def list_to_dict(project_list: List["ProjectMetadata"]) -> dict:
        projects_dict = defaultdict(list)
        for project in project_list:
            data = asdict(project.project_data)
            projects_dict[project.project_type.get_id()].append(data)
        return projects_dict

    @property
    def id(self):
        data_id = self.project_data.id
        type_id = self.project_type.get_id()
        return f"{type_id}:{data_id}"


@dataclass(frozen=True)
class Requirement:
    id: int
    description: str
    challenge: Challenge

    @classmethod
    def factory(cls, requirement_dict: dict, challenge: Challenge) -> "Requirement":
        req_id = int(requirement_dict["REQ_ID"])
        req_description = requirement_dict["REQ_Description"]
        return cls(req_id, req_description, challenge)


@dataclass(frozen=True)
class Recommendation:
    id: int
    general_ptbr: str
    general_en: str
    description_ptbr: str
    description_en: str
    reference: str
    challenge: Challenge

    @classmethod
    def factory(
        cls, recommendation_dict: dict, challenge: Challenge
    ) -> "Recommendation":
        rec_id = int(recommendation_dict["REC_ID"])
        rec_general_ptbr = recommendation_dict["REC_General_Portuguese"]
        rec_general_en = recommendation_dict["REC_General_English"]
        rec_description_ptbr = recommendation_dict["REC_Description_Portuguese"]
        rec_description_en = recommendation_dict["REC_Description_English"]
        rec_reference = recommendation_dict["REC_Reference"]
        return cls(
            rec_id,
            rec_general_ptbr,
            rec_general_en,
            rec_description_ptbr,
            rec_description_en,
            rec_reference,
            challenge,
        )


@dataclass(frozen=True)
class ChallengeInstance:
    challenge: Challenge
    location: Location
    message: str = ""

    def __dict_factory_override__(self):
        normal_dict = {k: getattr(self, k) for k in self.__dataclass_fields__}
        result_dict = {}
        for key, value in normal_dict.items():
            if isinstance(value, Challenge):
                result_dict[key] = value.to_dict()
            else:
                result_dict[key] = value
        return result_dict


@dataclass(frozen=True)
class StackDefinition:
    type: ProjectType
    dependencies: List[Dependency]


class ProjectReportMismatchingMetadataException(CPLightHouseException):
    pass


@dataclass(frozen=True)
class ProjectReport:
    metadata: ProjectMetadata
    challenges: Set[ChallengeInstance]

    def __iadd__(self, other):
        if self.metadata == other.metadata:
            self.challenges.update(other.challenges)
            return self
        raise ProjectReportMismatchingMetadataException

    @property
    def id(self):
        return f"{self.metadata.id}"


@dataclass(frozen=True)
class SourceFile:
    path: Path
    content: str


@dataclass
class ProjectReportContainer:
    report_container: Dict[str, ProjectReport] = field(default_factory=dict)

    def accumulate(self, report: ProjectReport):
        if report:
            report_id = report.id
            if self.report_container.get(report_id):
                self.report_container[report_id] += report
            else:
                self.report_container[report_id] = report

    def reports_generator(self) -> Generator[ProjectReport, None, None]:
        for report in self.report_container.values():
            yield report

    def list(self) -> List[ProjectReport]:
        report_list = list(self.reports_generator())
        return report_list

    def get_serializable_list(self) -> List[dict]:
        serializable_list = [asdict(report) for report in self.reports_generator()]
        return serializable_list

    def get_dict(self) -> dict:
        report_dict = {"reports": self.get_serializable_list()}
        return report_dict
