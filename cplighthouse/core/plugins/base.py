from abc import ABC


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
