from collections import defaultdict
from typing import ContextManager, List

from cplighthouse.core.abstract_layer import (
    ProjectMetadata,
    ProjectReport,
    ProjectReportContainer,
)
from cplighthouse.core.managers import IdentifierPluginFactory, TCDetectorPluginFactory


def identify_stacks(
    managers: List[ContextManager], options: defaultdict
) -> List[ProjectMetadata]:
    """
    identify tech stacks that exist in a folder structure
    """

    stacks_list = []
    plugin_factory = IdentifierPluginFactory(options, managers)
    project_folders = options["project_folders"]
    for identifier_plugin in plugin_factory.yield_identifier_plugins():
        for folder in project_folders:
            stack = identifier_plugin.identify_stack(folder)
            stacks_list.extend(stack)
    return stacks_list


# 1.receber uma lista de gerenciadores de contexto e opções
# gerenciadores de contexto são objetos que implementam o método __enter__ e __exit__
# opções são um dicionário padrão que vem com as opções da linha de comando
# 2. receber uma lista de projetos
#
def detect_technical_challenges(
    managers: List[ContextManager], options: defaultdict  # noqa
) -> List[ProjectReport]:
    """
    detect technical challenges that exist in a folder structure
    """

    report_container = ProjectReportContainer()
    plugin_factory = TCDetectorPluginFactory(options, managers)
    projects: List[ProjectMetadata] = options["projects"]
    for detector_plugin in plugin_factory.yield_plugins():
        for report in detector_plugin.detect_tcs_in_projects(projects):
            report_container.accumulate(report)
    return report_container.list()
