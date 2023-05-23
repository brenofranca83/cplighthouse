import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Generator, List, Set

from cplighthouse.core.stack_identifiers import (
    Dependency,
    IdentifierPlugin,
    ProjectMetadata,
    ProjectType,
)

PATHS_TO_AVOID = ["node_modules", ".git", ".angular"]
SOURCE_EXTENSIONS = [".ts", ".js", ".html", ".css"]

dependency_set_factory = Dependency.set_factory_from_dict


@dataclass
class PackageJson:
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

    def get_dependency_names_list(self) -> List[str]:
        dependencies = self.get_dependency_list()
        names = [dependency.name for dependency in dependencies]
        return names


@dataclass
class AngularProject:
    name: str
    sourceRoot: Path = field(default_factory=Path)  # noqa
    source_files: List[Path] = field(default_factory=list)

    @classmethod
    def list_factory_from_dict(
        cls, folder_path: Path, projects_dict: dict
    ) -> List["AngularProject"]:
        projects = []
        for project_name, project_dict in projects_dict.items():
            project = cls.factory_project(folder_path, project_dict, project_name)
            projects.append(project)
        return projects

    @classmethod
    def factory_project(cls, angular_json_folder_path, project_dict, project_name):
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
class AngularWorkspace:
    name: str
    path: Path
    projects: List[AngularProject]

    @classmethod
    def factory(cls, package_json: PackageJson):
        root_path = package_json.path.parent
        angular_json_path = root_path / Path("angular.json")
        with angular_json_path.open(encoding="UTF-8") as file:
            angular_json_dict = json.load(file)
        name = package_json.name
        path = root_path
        projects = AngularProject.list_factory_from_dict(
            root_path, angular_json_dict["projects"]
        )
        angular_workspace = cls(name, path, projects)
        return angular_workspace


class AngularIdentifierPlugin(IdentifierPlugin):
    @staticmethod
    def get_project_type() -> ProjectType:
        return ProjectType(
            name="angular",
            version=">=6,^16",
            metadata_file_names=[
                "package.json",
                "angular.json",
            ],
            source_file_patterns=[
                "ts",
                "css",
                "html",
            ],
        )

    def identify_specific_stack(self, folder: str) -> List[ProjectMetadata]:
        """
        recursively identify angular projects in a folder
        """
        projects_list = []
        folder_path = Path(folder)

        for package_json in self.get_all_angular_package_json_files(folder_path):
            angular_workspace = AngularWorkspace.factory(package_json)
            source_files = []
            for angular_nested_project in angular_workspace.projects:
                source_files.extend(angular_nested_project.source_files)
            dependency_list = package_json.get_dependency_list()
            project = ProjectMetadata(
                type=self.plugin_name,
                name=package_json.name,
                path=package_json.path,
                dependencies=dependency_list,
                source_files=source_files,
            )
            projects_list.append(project)
        return projects_list

    def get_all_package_json_files(
        self, directory: Path
    ) -> Generator[PackageJson, None, None]:
        for path in directory.iterdir():
            if self.is_package_json(path):
                package_json = self.load_package_json(path)
                yield package_json
            elif self.is_valid_sub_folder(path):
                yield from self.get_all_package_json_files(path)

    def get_all_angular_package_json_files(
        self, directory: Path
    ) -> Generator[PackageJson, None, None]:
        for package_json in self.get_all_package_json_files(directory):
            if self.does_it_depend_on_angular(package_json):
                yield package_json

    def load_package_json(self, package_json_path: Path) -> PackageJson:
        with package_json_path.open(encoding="UTF-8") as file:
            package_json_dict = json.load(file)
        package_json_dict["path"] = package_json_path
        package_json = PackageJson(**package_json_dict)
        return package_json

    def does_it_depend_on_angular(self, package_json: PackageJson) -> bool:
        for dependency_name in package_json.get_dependency_names_list():
            if self.has_found_angular_name(dependency_name):
                return True
        return False

    def has_found_angular_name(self, dependency_name):
        found_angular = dependency_name.lower().find("angular") >= 0
        return found_angular

    def is_valid_sub_folder(self, path):
        result = path.is_dir() and not self.is_a_path_to_avoid(path)
        return result

    def is_a_path_to_avoid(self, path):
        result = path.name.lower() in PATHS_TO_AVOID
        return result

    def is_package_json(self, path: Path):
        result = path.is_file() and path.name.lower() == "package.json"
        return result
