from collections import defaultdict
from typing import ContextManager, List

from cplighthouse.core.abstract_layer import ProjectMetadata
from cplighthouse.core.managers import DetectorPluginFactory, IdentifierPluginFactory


def identify_stacks(
    managers: List[ContextManager], options: defaultdict
) -> List[ProjectMetadata]:
    """
    identify tech stacks that exist in a folder structure
    """

    stacks_list = []
    plugin_factory = IdentifierPluginFactory(options, managers)
    folder = options["folder"]
    for identifier_plugin in plugin_factory.yield_identifier_plugins():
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
) -> List[ProjectMetadata]:
    """
    detect technical challenges that exist in a folder structure
    """

    challenges_list = []
    plugin_factory = DetectorPluginFactory()
    projects: List[ProjectMetadata] = options["projects"]
    for detector_plugin in plugin_factory.yield_plugins():
        for project in projects:
            for source_file in project.project_data.source_files:
                source_code = source_file.read_text()
                challenge = detector_plugin.detect_tcs(source_code)
                if challenge:
                    challenges_list.extend((source_file, challenge))
    return challenges_list
