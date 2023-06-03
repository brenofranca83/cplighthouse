from collections import defaultdict
from typing import ContextManager, List

from cplighthouse.core.managers import IdentifierPluginFactory
from cplighthouse.core.stack_identifiers import ProjectMetadata


def identify_stacks(
    managers: List[ContextManager], options: defaultdict
) -> List[ProjectMetadata]:
    """
    identify tech stacks that exist in a folder structure
    """

    stacks_list = []
    identifier_factory = IdentifierPluginFactory(options, managers)
    folder = options["folder"]
    for identifier_plugin in identifier_factory.get_plugins():
        stack = identifier_plugin.identify_stack(folder)
        stacks_list.extend(stack)
    return stacks_list
