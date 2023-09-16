import json
from pathlib import Path
from typing import Set, Union

import fastjsonschema

from cplighthouse.core.exceptions import CPLightHouseException
from cplighthouse.core.stack_identifiers import BuildInfoProvider, Dependency

dependency_set_factory = Dependency.set_factory_from_dict

this_folder = Path(__file__).parent
package_json_schema_path = this_folder / "package-json-schema.json"
with package_json_schema_path.open(encoding="UTF-8") as schema:
    package_json_schema = json.load(schema)
validate_package_json_function = fastjsonschema.compile(package_json_schema)


class PackageJson(BuildInfoProvider):
    @classmethod
    def factory(cls, path: Path) -> Union["PackageJson", None]:
        try:
            package_json_dict = cls.loads_package_json_or_raises_exception(path)
            package_json = cls(path, package_json_dict)
            return package_json
        except InvalidPackageJsonException:
            return None

    @classmethod
    def loads_package_json_or_raises_exception(cls, path):
        try:
            with path.open(encoding="UTF-8") as file:
                package_json_dict = json.load(file)
            return package_json_dict
        except json.JSONDecodeError as error:
            raise InvalidPackageJsonException(
                "The package.json file is not a valid json file"
            ) from error

    def __init__(self, file: Path, package_json: dict):
        self._assert_package_json(package_json)
        self._package_json_dict = package_json
        self.path = file
        self.name = self._get_project_name()
        self._initiate_dependencies()

    def _assert_package_json(self, package_json_dict):
        try:
            validate_package_json_function(package_json_dict)
        except fastjsonschema.JsonSchemaValueException as exception:
            raise InvalidPackageJsonException(exception.message) from exception

    def _get_project_name(self) -> str:
        try:
            name_from_json = self._package_json_dict.get("name")
            project_name = name_from_json or self.path.parent.name
            return project_name
        except AttributeError as error:
            raise NamelessPackageJsonProjectException(
                "The package.json file does not have a name field and it is not in a folder"
            ) from error

    def _initiate_dependencies(self):
        self.dependencies = self._get_dependency_set("dependencies")
        self.devDependencies = self._get_dependency_set("devDependencies")
        self.peerDependencies = self._get_dependency_set("peerDependencies")
        self.optionalDependencies = self._get_dependency_set("optionalDependencies")

        self.all_dependencies_set = self.dependencies.union(
            self.devDependencies,
            self.peerDependencies,
            self.optionalDependencies,
        )
        self.all_dependencies_list = list(self.all_dependencies_set)
        self.all_dependency_names_set = {
            dependency.name for dependency in self.all_dependencies_set
        }

    def _get_dependency_set(self, dependency_set_name: str) -> Set[Dependency]:
        dependency_set = self._package_json_dict.get(dependency_set_name, {})
        return dependency_set_factory(dependency_set)

    def __getattr__(self, item):
        """This method will try to get unknown attributes from the json dict."""
        return self._package_json_dict.get(item)

    def has_dependency(self, name: str) -> bool:
        for dependency in self.all_dependency_names_set:
            if name in dependency:
                return True
        return False

    def get_info(self) -> dict:
        package_json_dict = {
            "name": self.name,
            "path": self.path,
            "dependencies": self.all_dependencies_list,
        }
        return package_json_dict


class PackageJsonException(CPLightHouseException):
    pass


class InvalidPackageJsonException(PackageJsonException):
    pass


class NamelessPackageJsonProjectException(PackageJsonException):
    pass
