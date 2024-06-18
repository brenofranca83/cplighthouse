from abc import ABC, abstractmethod

from cplighthouse.core.abstract_layer import Resource


def flatten(string: str):
    return string.lower().replace("_", "").replace("-", "").replace(" ", "")


class Plugin(ABC):  # noqa: B024
    """Abstract class that implements the base logic to plugins."""

    def __init__(self):
        self.plugin_name = self.__class__.get_plugin_name()

    @classmethod
    def get_plugin_name(cls):
        base_classes_names = cls._get_base_classes_names()
        plugin_name = flatten(cls.__name__)
        for name in base_classes_names:
            plugin_name = plugin_name.replace(name, "")
        return plugin_name

    @classmethod
    def _get_base_classes_names(cls):
        self_name = flatten(cls.__name__)
        object_name = "object"
        names_to_remove = {self_name, object_name}
        classes_names = [
            flatten(class_object.__name__)
            for class_object in cls.__mro__
            if flatten(class_object.__name__) not in names_to_remove
        ]
        return classes_names


class MiddlewarePlugin(Plugin):

    @abstractmethod
    def process_started(self, resource: Resource):
        """Callback function that is called when a middleware tracked process starts.

        No plugin has run yet, this is the very beginning of the process.
        The resource object is shared among all plugin instances, this way you
        can identify other installed plugins, share information among them, and pass information
        across other events along the plugin life cycle. Here you can set up specific
        parameters to your plugin and others for the process.

        Args:
            resource (Resource): a resource object, you can read and write it to pass\
            information across life cycle steps.
        """

    @abstractmethod
    def process_ended(self, resource: Resource):
        """Callback function that is called when the middleware tracked process ends.

        The resource object is shared among all plugin instances, this way you
        can identify other installed plugins, share information among them, and pass information
        across other events along the process life cycle. Here you can take a pick on
        many things that happened during the process.

        Args:
            resource (Resource): a resource object, you can read and write it to pass\
            information across life cycle steps.
        """

    @abstractmethod
    def plugin_started(self, plugin: Plugin, resource: Resource):
        """
        Callback function that is called when the plugin process starts.

        A plugin has started, it is going to run a potentially long process.
        You can use this event to check what plugin has started its own process.
        The resource object is shared among all Plugins, this way you can identify
        other installed plugins, share information among them, and pass information
        across other events along the plugin life cycle.

        Args:
            plugin (Plugin): The plugin that has started.
            resource (Resource): a resource object, you can read and write it to pass\
            information across life cycle steps.
        """

    @abstractmethod
    def plugin_ended(self, plugin: Plugin, resource: Resource):
        """
        Callback function that is called when the plugin process ends.

        A specific plugin has ended its whole process. You can use this event to check
        what plugin has finished. The resource dict is an object that is shared among
        all Plugins, this way you can identify other plugins are installed, you can
        share information across plugins, and you can pass information across other
        events along the plugin life cycle.

        Args:
            plugin (Plugin): The plugin that has ended.
            resource (Resource): a resource object, you can read and write it to pass\
            information across life cycle steps.
        """
