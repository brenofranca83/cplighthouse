from collections import defaultdict
from typing import ContextManager

from cplighthouse.core.managers import IdentifierPluginFactory


def identify_stacks(folder: str, context_manager: ContextManager) -> dict:
    """
    identify tech stacks that exist in a folder structure
    """

    stacks_dict = defaultdict(list)
    identifier_factory = IdentifierPluginFactory(context_manager)

    for identifier_plugin in identifier_factory.get_plugins():
        identifier_plugin.identify_stack_and_cache(folder, stacks_dict)

    return stacks_dict
