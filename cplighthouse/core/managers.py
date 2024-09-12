import importlib
import inspect
import logging
import pkgutil
from abc import ABC, abstractmethod
from collections import defaultdict
from contextlib import nullcontext
from dataclasses import dataclass, field
from functools import partial
from typing import ContextManager, List, Union

from cplighthouse.core.abstract_layer import ProjectMetadata, ProjectReport, Resource
from cplighthouse.core.exceptions import CPLightHouseException
from cplighthouse.core.plugins.base import MiddlewarePlugin
from cplighthouse.core.plugins.stack_identifiers import (
    IdentificationProcessPlugin,
    IdentifierPlugin,
    SimpleIdentificationProcessPlugin,
)
from cplighthouse.core.plugins.tc_detectors import (
    SimpleTCDetectionProcessPlugin,
    TCDetectionProcessPlugin,
    TCDetectorPlugin,
)

logger = logging.getLogger(__name__)
default_dict_of_dicts = partial(defaultdict, dict)


@dataclass
class MiddlewareDispatcher:
    """
    A dispatcher for middlewares that implement the MiddlewarePlugin interface.
    """

    resource: Resource
    middlewares: List[MiddlewarePlugin] = field(default_factory=list)

    def __getattr__(self, method_name):
        """
        This method is called when an attribute or method is not found in the
        dispatcher. It will return a method that will call the method_name in all the
        middlewares that implement it. This is designed to prevent the dispatcher from
        having to know beforehand all the methods from all the middlewares. Just add a
        new method to the middleware and call it from the dispatcher.
        @param method_name:
        @return:
        """

        def middleware_method_notification_with_resource(*args, **kwargs):
            args += (self.resource,)
            for middleware in self.middlewares:
                if hasattr(middleware, method_name):
                    getattr(middleware, method_name)(*args, **kwargs)

        return middleware_method_notification_with_resource

    def __enter__(self):
        self.resource.__enter__()
        self.process_started()
        return self

    def __exit__(self, *args):
        self.process_ended()
        self.resource.__exit__(*args)


class PluginManager:
    """
    A class that discovers specific plugins and returns them. The plugins must be
    subclasses of the plugin_base_class in the constructor and must be found under the
    cplighthouse.plugins module.
    """

    def __init__(self, plugin_base_class: type, classes_to_skip: List[type] = None):
        self.package_name = "cplighthouse.plugins"
        self.plugin_base_class = plugin_base_class
        self.plugins = []
        self.skip_classes = classes_to_skip or []

    def discover_plugins(self):
        """
        Discover all the plugins that are subclasses of the plugin_base_class and store
        them in a list accessed by the plugins property.
        @return:
        """
        module_names = self._scan_submodules_recursively(self.package_name)
        for module_name in module_names:
            module = importlib.import_module(module_name)
            for name in dir(module):
                obj = getattr(module, name)
                if self._obj_is_strictly_a_concrete_subclass(obj):
                    self.plugins.append(obj)

    def _obj_is_strictly_a_concrete_subclass(self, obj):
        all_conditions = (
            isinstance(obj, type)
            and issubclass(obj, self.plugin_base_class)
            and inspect.isabstract(obj) is False
            and self._is_not_a_class_to_skip(obj)
        )
        return all_conditions

    def _is_not_a_class_to_skip(self, obj):
        return obj not in self.skip_classes

    def _scan_submodules_recursively(self, module_name):
        submodules = []
        module = importlib.import_module(module_name)
        for _, submodule_name, is_package in pkgutil.iter_modules(module.__path__):
            full_submodule_name = f"{module_name}.{submodule_name}"
            if is_package:
                submodules_list = self._scan_submodules_recursively(full_submodule_name)
                submodules.extend(submodules_list)
            else:
                submodules.append(full_submodule_name)
        return submodules

    def load_plugins(self, *args, **kwargs):
        """
        Load the plugins that were discovered by instantiating them with the arguments
        @param args:
        @param kwargs:
        @return:
        """
        self.plugins = [plugin(*args, **kwargs) for plugin in self.plugins]


class PluginFactory(ABC):
    """Abstract class that implements the base logic to plugin factories."""

    def __init__(
        self, options: defaultdict, context_managers: List[ContextManager] = None
    ):
        self.context_managers = (
            context_managers if context_managers else [nullcontext()]
        )
        self.middleware_manager = PluginManager(self.middleware, self.skip_middlewares)
        self.middleware_manager.discover_plugins()
        self.middleware_manager.load_plugins()
        self.resource = Resource(self.context_managers, options)
        self.middleware_dispatcher = MiddlewareDispatcher(
            self.resource, self.middleware_manager.plugins
        )
        self.plugin_manager = PluginManager(self.plugin)
        self.plugin_manager.discover_plugins()
        self.plugin_manager.load_plugins()
        self.decorate_plugins(self.middleware_dispatcher, self.plugin_manager.plugins)

    @property
    @abstractmethod
    def plugin(self) -> type:
        """Return the plugin class to be used in the process."""

    @property
    @abstractmethod
    def middleware(self) -> type:
        """Return the middleware class to be used in the process."""

    @property
    @abstractmethod
    def skip_middlewares(self) -> List[type]:
        """Return the middlewares to be skipped in the process."""

    def yield_plugins(self):
        """This generator yield plugins to be used in given processes."""
        with self.middleware_dispatcher:
            for plugin in self.plugin_manager.plugins:
                self.middleware_dispatcher.plugin_started(plugin)
                yield plugin
                self.middleware_dispatcher.plugin_ended(plugin)

    def decorate_plugins(self, dispatcher, plugins):  # noqa: B027
        """
        Decorate the plugins to track the process life cycle.
        @param dispatcher: middleware dispatcher
        @param plugins: list of plugins
        """


class IdentifierPluginFactory(PluginFactory):
    """
    A factory for plugins that implement the IdentifierPlugin interface. This factory
    will discover and load all the plugins that implement the interface and will return
    them when the get_plugins method is called. It also discovers and load all the
    plugins that implement the IdentificationProcessPlugin interface (Middlewares),
    installs them in the IdentifierPlugins and calls the methods
    plugin_started and plugin_ended on them.
    """

    @property
    def plugin(self) -> type:
        return IdentifierPlugin

    @property
    def middleware(self) -> type:
        return IdentificationProcessPlugin

    @property
    def skip_middlewares(self) -> List[type]:
        return [SimpleIdentificationProcessPlugin]

    def decorate_plugins(self, dispatcher, plugins):
        for plugin in plugins:
            plugin.identify_stack_metadata = self._identify_stack_metadata_decorator(
                plugin, dispatcher
            )

    @staticmethod
    def _identify_stack_metadata_decorator(plugin, dispatcher: MiddlewareDispatcher):
        generator_function = plugin.identify_stack_metadata

        def generator_wrapper(folder):
            for result in generator_function(folder):
                dispatcher.project_identified(plugin, result)
                yield result

        return generator_wrapper


class TCDetectorPluginFactory(PluginFactory):

    @property
    def plugin(self) -> type:
        return TCDetectorPlugin

    @property
    def middleware(self) -> type:
        return TCDetectionProcessPlugin

    @property
    def skip_middlewares(self) -> List[type]:
        return [SimpleTCDetectionProcessPlugin]

    def decorate_plugins(self, dispatcher, plugins):
        for plugin in plugins:
            self.patch_detect_tcs_in_project(dispatcher, plugin)

    @staticmethod
    def patch_detect_tcs_in_project(dispatcher, plugin):
        detect_tcs_in_project_method = plugin.detect_tcs_in_project

        def detect_tcs_in_project_wrapper(
            project: ProjectMetadata,
        ) -> Union[ProjectReport, None]:
            dispatcher.tc_project_detection_started(plugin, project)
            try:
                project_report = detect_tcs_in_project_method(project)
                dispatcher.tc_project_detection_ended(plugin, project, project_report)
                return project_report
            except CPLightHouseException:
                plugin_name = plugin.__class__.__name__
                project_path = str(project.project_data.path)
                warn_message = (
                    "Plugin (%s) raised a regular exception while detecting tcs in "
                    "Project (%s)"
                )
                logger.warning(warn_message, plugin_name, project_path, exc_info=True)
            except Exception:  # noqa
                plugin_name = plugin.__class__.__name__
                project_path = str(project.project_data.path)
                error_message = (
                    "Plugin (%s) raised an unknown exception while detecting tcs in "
                    "Project (%s)"
                )
                logger.error(error_message, plugin_name, project_path, exc_info=True)
            return None

        plugin.detect_tcs_in_project = detect_tcs_in_project_wrapper
