import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Set

from cplighthouse.core.stack_identifiers import BuildInfoProvider, Dependency

dependency_set_factory = Dependency.set_factory_from_dict


@dataclass
class PackageJson(BuildInfoProvider):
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
    workspaces: Optional[List[str]] = None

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
