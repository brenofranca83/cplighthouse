import json
import re
from abc import ABC, abstractmethod
from collections import defaultdict
from dataclasses import dataclass, field
from json import JSONDecodeError
from pathlib import Path
from typing import Any, Dict, Generator, List, Set

from cplighthouse.core.stack_identifiers import (
    Dependency,
    IdentifierPlugin,
    ProjectData,
    ProjectType,
    compile_file_names_regex,
)

PATHS_TO_AVOID = ["node_modules", ".git", ".angular"]
SOURCE_EXTENSIONS = [".ts", ".js", ".html", ".css"]

dependency_set_factory = Dependency.set_factory_from_dict


class InfoProvider(ABC):
    def get_id(self) -> str:
        if hasattr(self, "path"):
            path: Path = getattr(self, "path")
            return str(path.parent)
        return ""

    def update_info(self, info: dict):
        info.update(self.get_info())

    @abstractmethod
    def get_info(self) -> dict:
        """
        a dictionary with the information that the plugin wants to provide
        """


@dataclass
class PackageJson(InfoProvider):
    name: str
    version: str
    scripts: dict = field(default_factory=dict)
    private: bool = False
    dependencies: Set[Dependency] | Dict = field(default_factory=dict)
    devDependencies: Set[Dependency] | Dict = field(default_factory=dict)  # noqa
    peerDependencies: Set[Dependency] | Dict = field(default_factory=dict)  # noqa
    optionalDependencies: Set[Dependency] | Dict = field(default_factory=dict)  # noqa
    bundledDependencies: Set[Dependency] | Dict = field(default_factory=dict)  # noqa
    config: dict = field(default_factory=dict)
    path: Path = field(default_factory=Path)
    homepage: str = ""
    eslintConfig: dict = field(default_factory=dict)  # noqa
    resolutions: dict = field(default_factory=dict)
    browserslist: dict = field(default_factory=dict)  # noqa

    def __post_init__(self):
        self.dependencies = dependency_set_factory(self.dependencies)
        self.devDependencies = dependency_set_factory(self.devDependencies)
        self.peerDependencies = dependency_set_factory(self.peerDependencies)
        self.optionalDependencies = dependency_set_factory(self.optionalDependencies)
        self.bundledDependencies = dependency_set_factory(self.bundledDependencies)

    def get_dependency_list(self) -> List[Dependency]:
        complete_dependency_set: Set[Dependency] = set()
        dependencies_sets = [
            self.dependencies,
            self.devDependencies,
            self.peerDependencies,
            self.optionalDependencies,
            self.bundledDependencies,
        ]
        for dependency_set in dependencies_sets:
            complete_dependency_set = complete_dependency_set.union(dependency_set)
        return list(complete_dependency_set)

    def has_dependency(self, name: str) -> bool:
        for dependency in self.get_dependency_names_list():
            if name in dependency:
                return True
        return False

    def get_dependency_names_list(self) -> List[str]:
        dependencies = self.get_dependency_list()
        names = [dependency.name for dependency in dependencies]
        return names

    def get_info(self) -> dict:
        package_json_dict = {
            "name": self.name,
            "path": self.path,
            "dependencies": self.get_dependency_list(),
        }
        return package_json_dict

    @classmethod
    def factory(cls, path: Path) -> "PackageJson":
        with path.open(encoding="UTF-8") as file:
            package_json_dict = json.load(file)
        package_json_dict["path"] = path
        package_json = cls(**package_json_dict)
        return package_json


@dataclass
class AngularProject:
    name: str
    sourceRoot: Path = field(default_factory=Path)  # noqa
    source_files: List[Path] = field(default_factory=list)

    @classmethod
    def factory_list(cls, path: Path) -> List["AngularProject"]:
        projects = []
        with path.open(encoding="UTF-8") as file:
            angular_json_dict = json.load(file)
        projects_object = angular_json_dict.get("projects", {})
        for project_name, project_dict in projects_object.items():
            project = cls.factory(path.parent, project_dict, project_name)
            projects.append(project)
        return projects

    @classmethod
    def factory(cls, angular_json_folder_path, project_dict, project_name):
        source_root_str = project_dict.get("sourceRoot", "")
        source_root = angular_json_folder_path / Path(source_root_str)
        source_files = cls._get_source_file_paths(source_root)
        project = cls(
            name=project_name, sourceRoot=source_root, source_files=source_files
        )
        return project

    @classmethod
    def _get_source_file_paths(cls, source_root: Path) -> List[Path]:
        source_files = []
        for path in source_root.iterdir():
            if path.is_dir() and path.name.lower() not in PATHS_TO_AVOID:
                paths = cls._get_source_file_paths(path)
                source_files.extend(paths)
            elif path.is_file() and path.suffix.lower() in SOURCE_EXTENSIONS:
                source_files.append(path)
        return source_files


@dataclass
class AngularWorkspace(InfoProvider):
    name: str
    path: Path
    projects: List[AngularProject]

    @classmethod
    def factory(cls, path: Path):
        projects = AngularProject.factory_list(path)
        name = projects[0].name
        angular_workspace = cls(name, path, projects)
        return angular_workspace

    def get_all_source_files(self) -> List[Path]:
        source_files = []
        for project in self.projects:
            source_files.extend(project.source_files)
        return source_files

    def get_info(self) -> dict:
        angular_workspace_dict = {"source_files": self.get_all_source_files()}
        return angular_workspace_dict


class FilesAndFoldersIdentifierPlugin(IdentifierPlugin):
    FORBIDDEN_PATHS = ["node_modules", ".git", ".angular"]

    def __init__(self):
        super().__init__()
        self.forbidden_regex = compile_file_names_regex(self.FORBIDDEN_PATHS)

    @abstractmethod
    def load_metadata_object(self, path: Path) -> Any | None:
        """
        load metadata file from a file path or None (either if the file is
        malformed or target stack is not found after loading the file)
        @param path:
        @return:
        """

    @abstractmethod
    def get_projects_from_metadata(
        self, metadata_object: Any
    ) -> Generator[ProjectData, None, None]:
        """
        get an arbitrary number of projects from a metadata file
        @param metadata_object:
        @return:
        """

    def identify_specific_stack(
        self, folder: str
    ) -> Generator[ProjectData, None, None]:
        """
        identify all projects nested in a folder
        """
        folder_path = Path(folder)

        for metadata_object in self.get_metadata_objects(folder_path):
            for project in self.get_projects_from_metadata(metadata_object):
                yield project

    def get_metadata_objects(self, folder: Path) -> Generator[Any, None, None]:
        for path in folder.iterdir():
            if self.is_metadata_file(path):
                metadata_object = self.load_metadata_object(path)
                if metadata_object:
                    yield metadata_object
            elif self.is_valid_sub_folder(path):
                yield from self.get_metadata_objects(path)

    def is_metadata_file(self, path: Path) -> bool:
        is_metadata_found = False
        if path.is_file():
            metadata_pattern = self.get_project_type().metadata_regex
            name = path.name.lower()
            regex_result = metadata_pattern.search(name)
            is_metadata_found = isinstance(regex_result, re.Match)
        return is_metadata_found

    def is_valid_sub_folder(self, path):
        if path.is_dir():
            is_valid = not self.is_forbidden_path(path)
        else:
            is_valid = False
        return is_valid

    def is_forbidden_path(self, path):
        escaped_name = re.escape(path.name.lower())
        regex_result = self.forbidden_regex.search(escaped_name)
        result = isinstance(regex_result, re.Match)
        return result


class AngularIdentifierPlugin(FilesAndFoldersIdentifierPlugin):
    NAME, VERSION = "angular", ">=6,^16"
    PACKAGE_JSON, ANGULAR_JSON = "package.json", "angular.json"
    EXTENSIONS = ["ts", "css", "html"]

    def __init__(self):
        super().__init__()
        self.projects = defaultdict(dict)

    @staticmethod
    def get_project_type() -> ProjectType:
        cls = AngularIdentifierPlugin
        return ProjectType(
            name=cls.NAME,
            version=cls.VERSION,
            metadata_file_names=[cls.PACKAGE_JSON, cls.ANGULAR_JSON],
            source_file_extensions=cls.EXTENSIONS,
        )

    def get_projects_from_metadata(
        self, metadata_object: InfoProvider
    ) -> Generator[ProjectData, None, None]:
        project_root_folder = metadata_object.get_id()
        project_dict = self.projects[project_root_folder]
        metadata_object.update_info(project_dict)
        try:
            project = ProjectData(**project_dict)
            yield project
        except TypeError:
            pass

    def load_metadata_object(self, path: Path) -> InfoProvider | None:
        try:
            if path.name == self.PACKAGE_JSON:
                metadata_object = self.load_angular_package_json(path)
            else:
                metadata_object = AngularWorkspace.factory(path)
        except (JSONDecodeError, KeyError):
            metadata_object = None
        return metadata_object

    def load_angular_package_json(self, path) -> PackageJson | None:
        result = None
        package_json = PackageJson.factory(path)
        if package_json.has_dependency(self.NAME):
            result = package_json
        return result
