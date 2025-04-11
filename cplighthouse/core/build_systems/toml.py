import re
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Set, Union

import toml

from cplighthouse.core.abstract_layer import Dependency
from cplighthouse.core.exceptions import CPLightHouseException
from cplighthouse.core.plugins.stack_identifiers import BuildInfoProvider


class TomlException(CPLightHouseException):
    pass


class NamelessTomlProjectException(TomlException):
    pass


class InvalidTomlException(TomlException):
    pass


class UnsupportedTomlFormat(TomlException):
    pass


dependency_set_factory = Dependency.set_factory_from_dict


class TomlParserStrategy(ABC):
    def __init__(self, toml_dict):
        self._toml_dict = toml_dict
        self._metadata_dict = self._get_metadata_dict()

    def get_project_name(self) -> str:
        name_from_toml = self._metadata_dict.get("name")
        return name_from_toml or self.path.parent.name

    @abstractmethod
    def _get_metadata_dict(self) -> dict:
        pass

    @abstractmethod
    def get_dependencies(self) -> Set[Dependency]:
        pass

    @abstractmethod
    def get_group_dependencies(self) -> Set[Dependency]:
        pass


class PoetryParser(TomlParserStrategy):
    def _get_metadata_dict(self):
        return self._toml_dict["tool"]["poetry"]

    def get_project_name(self):
        try:
            name_from_toml = self._toml_dict["project"]["name"]
            return name_from_toml or self.path.parent.name
        except KeyError:
            return super().get_project_name()

    def _format_dependency(self, name: str, version):
        if isinstance(version, dict):
            version = version.get("version", "")
        return Dependency(name=name, version=version)

    def _get_formatted_dependency_set(self, dependencies_dict: dict):
        return set(
            self._format_dependency(name, version)
            for name, version in dependencies_dict.items()
        )

    def get_dependencies(self):
        dependencies_dict = self._metadata_dict.get("dependencies", {})
        return self._get_formatted_dependency_set(dependencies_dict)

    def get_dev_dependencies_in_old_notation(self):
        dependencies_dict = self._metadata_dict.get("dev-dependencies", {})
        return self._get_formatted_dependency_set(dependencies_dict)

    def get_group_dependencies(self):
        group_dependencies_set = set()
        group_dependencies_set.update(self.get_dev_dependencies_in_old_notation())
        for dependency_group in self._fetch_group_dependencies():
            group_dependencies_set.update(dependency_set_factory(dependency_group))
        return group_dependencies_set

    def _fetch_group_dependencies(self):
        groups_dict = self._metadata_dict.get("group", {})
        for group in groups_dict.values():
            yield group.get("dependencies", {})


class PEP621Parser(TomlParserStrategy):
    def _get_metadata_dict(self):
        return self._toml_dict["project"]

    def get_dependencies(self) -> Set[Dependency]:
        dependencies_list = self._metadata_dict.get("dependencies", [])
        dependencies_set = self.get_dependencies_set_from_list(dependencies_list)
        return dependencies_set

    def get_group_dependencies(self):
        dependency_groups_dict = self._metadata_dict.get("optional-dependencies", {})
        dependencies_set = set()
        for dependency_list in dependency_groups_dict.values():
            dependencies_set.update(
                self.get_dependencies_set_from_list(dependency_list)
            )
        return dependencies_set

    def _format_dependency(self, dependency_string: str):
        dependency = dependency_string.split(";")
        dependency = dependency[0].strip()
        match = re.match(r"([\w\-]+)(\[.*\])?(.*)", dependency)
        if match:
            name = match.group(1)
            version = match.group(3) or None
            return Dependency(name=name, version=version)
        return None

    def get_dependencies_set_from_list(
        self, dependencies_list: list[str]
    ) -> Set[Dependency]:
        dependencies_set = set()
        for dependency in dependencies_list:
            dependencies_set.add(self._format_dependency(dependency))
        return dependencies_set


class Toml(BuildInfoProvider):
    @classmethod
    def factory(cls, path: Path) -> Union["Toml", None]:
        try:
            toml_dict = cls.loads_toml_or_raises_exception(path)
            toml = cls(path, toml_dict)
            return toml
        except (InvalidTomlException, UnsupportedTomlFormat):
            return None

    @classmethod
    def loads_toml_or_raises_exception(cls, path):
        try:
            with path.open(encoding="UTF-8") as file:
                toml_content = toml.load(file)
            return toml_content
        except toml.decoder.TomlDecodeError as error:
            raise InvalidTomlException(
                f"The {path.name} is not a valid toml file"
            ) from error

    def __init__(self, file: Path, toml: dict):
        self.path = file
        self._toml_dict = toml
        self._parser = self._set_strategy()
        self.name = self._parser.get_project_name()
        self._initiate_dependencies()

    def _set_strategy(self) -> TomlParserStrategy:
        if "project" in self._toml_dict:
            return PEP621Parser(self._toml_dict)
        if "tool" in self._toml_dict and "poetry" in self._toml_dict["tool"]:
            return PoetryParser(self._toml_dict)

        raise UnsupportedTomlFormat(
            f"No strategy was found for parsing '{self.path.name}' content"
        )

    def _initiate_dependencies(self):
        self.dependencies = self._parser.get_dependencies()
        self.group_dependencies = self._parser.get_group_dependencies()
        self.all_dependencies_set = self.dependencies.union(self.group_dependencies)
        self.all_dependencies_list = list(self.all_dependencies_set)
        self.all_dependency_names_set = {
            dependency.name for dependency in self.all_dependencies_set
        }

    def __getattr__(self, item):
        """This method will try to get unknown attributes from the toml dict."""
        return self._toml_dict.get(item)

    def requires_python(self):
        if (
            self.has_dependency("python")
            or self._toml_dict["project"]["requires-python"]
        ):
            return True
        return False

    def has_dependency(self, name: str) -> bool:
        for dependency in self.all_dependency_names_set:
            if name in dependency:
                return True
        return False

    def get_info(self) -> dict:
        toml_dict = {
            "name": self.name,
            "path": self.path,
            "dependencies": self.all_dependencies_list,
        }
        return toml_dict
