"""
# Identifier Process Plugin

It might be useful to track the process of identification of a stack. You might track it
to provide feedback on the screen to the user, you might incrementally save information
about each identified stack along the way (you want to do that if you have a huge repository)
on a database, or your on file system, or even send it to a webserver.

**To implement this plugin, you need:**

- Implement a class that inherits from\
 **cplighthouse.core.stack_identifiers.IdentificationProcessPlugin** abstract class;
- You class should be anywhere under **cplighthouse.plugins**;
- YOU. ARE. DONE.

**Let the plugin system do the rest for you:**

- You don't have to do anything else, the dynamic loader will find it and load it for you;
- You don't need to instantiate the class, the dynamic loader will do it for you;
- You can implement a constructor, just don't pass it any arguments, as the dynamic loader\
 doesn't have a way to figure it that out (yet).
"""
from abc import ABC, abstractmethod
from collections import defaultdict
from dataclasses import asdict, dataclass, field
from functools import partial
from pathlib import Path
from typing import Any, ContextManager, Generator, List, Set, Union

from cplighthouse.core.exceptions import CPLightHouseException
from cplighthouse.core.finders import get_paths_generator
from cplighthouse.core.message_handlers import ResourceMessageHandler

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
        cache: dict = self.cache[name_of_project_metadata_tracker]
        project_metadata_list = cache.get("list")
        if project_metadata_list:
            project_metadata_dict = ProjectMetadata.list_to_dict(project_metadata_list)
            return project_metadata_dict

        return None

    def print_message(self, message_to_print):
        self.message_handler.print(message_to_print)

    def print_message_in_console(self, message_to_print):
        self.message_handler.print(message_to_print)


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


def flatten(string: str):
    return string.lower().replace("_", "").replace("-", "").replace(" ", "")


class Plugin(ABC):  # noqa: B024
    """Abstract class that implements the base logic to plugins."""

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

    @abstractmethod
    def get_project_type(self) -> ProjectType:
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
    """It represents a plugin that tracks the whole stack identification life cycle.

    This is an Abstract class (so it is not instantiated) that implements the interface
    of all the events fired through stack identification life cycle. You have to inherit
    from it and implement all the abstract methods. Don't worry if you are not interested
    in a specific method, just provide it an empty implementation.
    """

    @abstractmethod
    def process_started(self, resource: Resource):
        """Callback function that is called when the identification process starts.

        No plugin has run yet, this is the very beginning of the identification process.
        The resource object is shared among all IdentificationProcessPlugins, this way you
        can identify other installed plugins, share information among them, and pass information
        across other events along the identification life cycle. Here you can set up specific
        parameters to your plugin and others for the identification process.

        Args:
            resource (Resource): a resource object, you can read and write it to pass\
            information across life cycle steps.
        """

    @abstractmethod
    def process_ended(self, resource: Resource):
        """Callback function that is called when the identification process ends.

        The resource object is shared among all IdentificationProcessPlugins, this way you
        can identify other installed plugins, share information among them, and pass information
        across other events along the identification life cycle. Here you can take a pick on
        many things that happened during the identification process.

        Args:
            resource (Resource): a resource object, you can read and write it to pass\
            information across life cycle steps.
        """

    @abstractmethod
    def stack_identification_started(
        self,
        plugin: IdentifierPlugin,
        resource: Resource,
    ):
        """Callback function that is called when the identification process starts for a\
        specific tech stack.

        A specific identifier plugin has started, it is going to identify a specific tech stack.
        You can use this event to check what plugin has started its own stack identification
        process. The resource object is shared among all IdentificationProcessPlugins, this way
        you can identify other installed plugins, share information among them, and pass
        information across other events along the identification life cycle.

        Args:
            plugin (IdentifierPlugin): The identifier plugin that has started.
            resource (Resource): a resource object, you can read and write it to pass\
            information across life cycle steps.
        """

    @abstractmethod
    def stack_identification_ended(
        self,
        plugin: IdentifierPlugin,
        resource: Resource,
    ):
        """Callback function that is called when the identification process ends for a specific\
        tech stack.

        A specific identifier plugin has ended its tech stack identification process.
        You can use this event to check what plugin has ended its own stack identification
        process. The context manager is provided by the cplighthouse tool, in this version it is
        just a rich console object, so you could write something on the screen. The resource
        dict is an object that is shared among all IdentificationProcessPlugins, this way you
        can identify other plugins are installed, you can share information across plugins,
        and you can pass information across other events along the identification life cycle.

        Args:
            plugin (IdentifierPlugin): The identifier plugin that has ended.
            resource (Resource): a resource object, you can read and write it to pass\
            information across life cycle steps.
        """

    @abstractmethod
    def project_identified(
        self,
        plugin: IdentifierPlugin,
        project: ProjectMetadata,
        resource: Resource,
    ):
        """
        Callback function that is called when a project has been identified.

        This is one of many projects that the current plugin can identify.
        You can use this event to check metadata about the project that was just identified.
        The context manager is provided by the cplighthouse tool, in this version it is just
        a rich console object, so you could write something on the screen. The resource dict
        is an object that is shared among all IdentificationProcessPlugins, this way you can
        identify other plugins are installed, you can share information across plugins, and
        you can pass information across other events along the identification life cycle.

        Args:
            plugin (IdentifierPlugin): The identifier plugin that has ended.
            project (ProjectMetadata): The metadata information about the identified project.
            resource (Resource): a resource object, you can read and write it to pass\
            information across life cycle steps.
        """


class SimpleIdentificationProcessPlugin(IdentificationProcessPlugin):
    """This plugin does nothing, it is just a placeholder for simple plugins to inherit from."""

    def process_started(self, resource: Resource):
        """Callback function that is called when the identification process starts.

        No plugin has run yet, this is the very beginning of the identification process.
        The resource object is shared among all IdentificationProcessPlugins, this way you
        can identify other installed plugins, share information among them, and pass information
        across other events along the identification life cycle. Here you can set up specific
        parameters to your plugin and others for the identification process.

        Args:
            resource (Resource): a resource object, you can read and write it to pass\
            information across life cycle steps.
        """

    def process_ended(self, resource: Resource):
        """Callback function that is called when the identification process ends.

        The resource object is shared among all IdentificationProcessPlugins, this way you
        can identify other installed plugins, share information among them, and pass information
        across other events along the identification life cycle. Here you can take a pick on
        many things that happened during the identification process.

        Args:
            resource (Resource): a resource object, you can read and write it to pass\
            information across life cycle steps.
        """

    def stack_identification_started(
        self,
        plugin: IdentifierPlugin,
        resource: Resource,
    ):
        """Callback function that is called when the identification process starts for a\
        specific tech stack.

        A specific identifier plugin has started, it is going to identify a specific tech stack.
        You can use this event to check what plugin has started its own stack identification
        process. The resource object is shared among all IdentificationProcessPlugins, this way
        you can identify other installed plugins, share information among them, and pass
        information across other events along the identification life cycle.

        Args:
            plugin (IdentifierPlugin): The identifier plugin that has started.
            resource (Resource): a resource object, you can read and write it to pass\
            information across life cycle steps.
        """

    def stack_identification_ended(
        self,
        plugin: IdentifierPlugin,
        resource: Resource,
    ):
        """Callback function that is called when the identification process ends for a specific\
        tech stack.

        A specific identifier plugin has ended its tech stack identification process.
        You can use this event to check what plugin has ended its own stack identification
        process. The context manager is provided by the cplighthouse tool, in this version it is
        just a rich console object, so you could write something on the screen. The resource
        dict is an object that is shared among all IdentificationProcessPlugins, this way you
        can identify other plugins are installed, you can share information across plugins,
        and you can pass information across other events along the identification life cycle.

        Args:
            plugin (IdentifierPlugin): The identifier plugin that has ended.
            resource (Resource): a resource object, you can read and write it to pass\
            information across life cycle steps.
        """

    def project_identified(
        self,
        plugin: IdentifierPlugin,
        project: ProjectMetadata,
        resource: Resource,
    ):
        """
        Callback function that is called when a project has been identified.

        This is one of many projects that the current plugin can identify.
        You can use this event to check metadata about the project that was just identified.
        The context manager is provided by the cplighthouse tool, in this version it is just
        a rich console object, so you could write something on the screen. The resource dict
        is an object that is shared among all IdentificationProcessPlugins, this way you can
        identify other plugins are installed, you can share information across plugins, and
        you can pass information across other events along the identification life cycle.

        Args:
            plugin (IdentifierPlugin): The identifier plugin that has ended.
            project (ProjectMetadata): The metadata information about the identified project.
            resource (Resource): a resource object, you can read and write it to pass\
            information across life cycle steps.
        """


class BuildInfoProvider(ABC):
    """It represents a plugin that provides information about a specific project."""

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


class ProjectDataBuildProvider(ProjectData, BuildInfoProvider):
    """It represents a plugin that provides information about a specific project."""

    def get_info(self) -> dict:
        info = asdict(self)
        info[
            "dependencies"
        ] = self.dependencies  # this preserves dependencies instances
        return info


class FilesAndFoldersIdentifierPluginImproperlyConfiguredError(CPLightHouseException):
    def __init__(self, plugin):
        plugin_name = plugin._get_plugin_name()
        name = plugin.NAME
        version = plugin.VERSION
        build_descriptors = plugin.BUILD_DESCRIPTORS
        build_descriptors_extensions = plugin.BUILD_DESCRIPTORS_EXTENSIONS
        source_extensions = plugin.SOURCE_EXTENSIONS
        self.message = (
            f"Plugin {plugin_name} must properly set the attributes"
            f"{name=}, {version=}, "
            f"{build_descriptors=} or {build_descriptors_extensions=}, "
            f"and {source_extensions=} attributes."
        )
        super().__init__(self.message)


class FilesAndFoldersIdentifierPlugin(IdentifierPlugin):
    """This plugin identifies projects by looking for specific files and folders in the"""

    # Mandatory attributes
    # Name of the stack and its version
    NAME, VERSION = "", ""
    # a list of buid descriptor files (e.g., package.json, pom.xml) that describe the project
    BUILD_DESCRIPTORS = []
    # Don't mix this with BUILD_DESCRIPTORS, choose one or the other
    # a list of buid descriptor extensions (e.g., csproj, json) that describe the project
    BUILD_DESCRIPTORS_EXTENSIONS = []
    # a list of source file extensions (e.g., js, java, py, css) that the project uses
    SOURCE_EXTENSIONS = []
    # Optional attributes
    # a list of standard paths that the plugin should avoid
    FORBIDDEN_PATHS = ["node_modules", ".git", ".angular"]
    # an extended list of paths that the plugin should avoid
    EXTENDED_FORBIDDEN_PATHS = []

    def __init__(self):
        super().__init__()
        mandatory_attributes_are_set = all(
            [
                self.NAME,
                self.VERSION,
                bool(self.BUILD_DESCRIPTORS) ^ bool(self.BUILD_DESCRIPTORS_EXTENSIONS),
                self.SOURCE_EXTENSIONS,
            ]
        )
        if mandatory_attributes_are_set:
            self._set_project_type()
        else:
            raise FilesAndFoldersIdentifierPluginImproperlyConfiguredError(self)

    def _set_project_type(self):
        self.FORBIDDEN_PATHS.extend(self.EXTENDED_FORBIDDEN_PATHS)
        if self.BUILD_DESCRIPTORS:
            self._project_type = ProjectType(
                name=self.NAME,
                version=self.VERSION,
                metadata_file_names=self.BUILD_DESCRIPTORS,
                source_file_extensions=self.SOURCE_EXTENSIONS,
            )
        else:
            self._project_type = ProjectType(
                name=self.NAME,
                version=self.VERSION,
                metadata_file_extensions=self.BUILD_DESCRIPTORS_EXTENSIONS,
                source_file_extensions=self.SOURCE_EXTENSIONS,
            )

    def get_project_type(self) -> ProjectType:
        return self._project_type

    @abstractmethod
    def load_metadata_object(
        self, path: Path
    ) -> Generator[BuildInfoProvider | ProjectData, None, None]:
        """Load metadata objects from a file path

        Args:
             path (Path): The path to the metadata file
        Returns:
            A generator of metadata objects
        """

    @abstractmethod
    def get_projects_from_metadata(
        self, metadata_object: BuildInfoProvider | ProjectData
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
            yield from self.project_generator(metadata_object)

    def project_generator(self, metadata_object) -> Generator[ProjectData, None, None]:
        for project in self.get_projects_from_metadata(metadata_object):
            project_type = self.get_project_type()
            project.populate_source_files(project_type, self.FORBIDDEN_PATHS)
            yield project

    def get_metadata_objects(self, folder: Path) -> Generator[Any, None, None]:
        for path in self.metadata_path_generator(folder):
            yield from self.load_metadata_object(path)

    def metadata_path_generator(self, folder: Path) -> Generator[Path, None, None]:
        project_type = self.get_project_type()
        yield from project_type.metadata_path(folder, self.FORBIDDEN_PATHS)


class SimpleFilesAndFoldersIdentifierPlugin(FilesAndFoldersIdentifierPlugin):
    """Inherit from this class if your metadata extraction is simple.

    This class will take care of the boilerplate code for you, so you just
    have to implement `load_metadata_object`
    """

    def get_projects_from_metadata(
        self, metadata_object: BuildInfoProvider | ProjectData
    ) -> Generator[ProjectData, None, None]:
        if isinstance(metadata_object, ProjectData):
            yield metadata_object
