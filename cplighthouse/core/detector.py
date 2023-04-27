from collections import defaultdict

from cplighthouse.core.managers import MiddlewareDispatcher
from cplighthouse.plugins.asp_net_identifier import ASPNetIdentifierPlugin


def get_plugins_for_stack_identification(middleware_dispatcher):
    """
    get the list of plugins that can identify tech stacks
    """
    plugins = load_plugins(middleware_dispatcher)
    for plugin in plugins:
        middleware_dispatcher.stack_identification_started(plugin)
        yield plugin
        middleware_dispatcher.stack_identification_ended(plugin)


def load_plugins(middleware_dispatcher):
    plugins = [ASPNetIdentifierPlugin(middleware_dispatcher)]
    return plugins


def identify_stacks(folder: str, middleware_dispatcher: MiddlewareDispatcher) -> dict:
    """
    identify tech stacks that exist in a folder structure
    """

    stacks_dict = defaultdict(list)

    with middleware_dispatcher:
        for identifier_plugin in get_plugins_for_stack_identification(
            middleware_dispatcher
        ):
            tech_stack_projects = identifier_plugin.identify_stack(folder)
            stacks_dict[identifier_plugin.project_type].extend(tech_stack_projects)

    return stacks_dict
