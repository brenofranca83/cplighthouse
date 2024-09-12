from abc import ABC
from typing import List, Union

from cplighthouse.core.abstract_layer import (
    ProjectMetadata,
    ProjectReport,
    ProjectType,
    StackDefinition,
)
from cplighthouse.core.plugins.tc_detectors import ProjectLevelTCDetectorPlugin
from cplighthouse.core.technical_challenges import Challenge


class LegacyDependenciesDetector(ProjectLevelTCDetectorPlugin, ABC):
    """Class to detect legacy dependencies in projects."""

    def __init__(self):
        super().__init__()
        self.challenge = Challenge.LEGACY_DEPENDENCIES

    @property
    def challenges(self) -> List[Challenge]:
        return [self.challenge]

    def detect_tcs_in_project(
        self, project: ProjectMetadata
    ) -> Union[ProjectReport, None]:
        # 0. utilizar uma estrutura abstrata que define o nível abstrato

        # 1 - O nível abstrato é
        # 1.1 detectar a presença da(s) ferramenta(s) utilizada(s)
        # 1.2 rodar ferramentas pré-detecção
        # 1.3 rodar a detecção
        # 1.4 coletar o resultado da detecção
        # 1.5 rodar ferramentas pós-detecção

        return None


class CSharpLegacyDependenciesDetector(LegacyDependenciesDetector):

    # 2 - O nível concreto é
    # 2.1 definir as ferramentas a serem utilizadas
    # 2.2 A ordem dos comandos e os parâmetros
    # 2.3 O algoritmo de parsing do resultado da detecção

    @property
    def stacks(self):
        project_type = ProjectType(
            name="aspnet",
            version="^8",
            source_file_extensions=[
                "cs",
                "css",
                "htm",
                "html",
                "xhtml",
                "cshtml",
                "asp",
                "aspx",
            ],
            metadata_file_extensions=["csproj"],
        )
        definition = StackDefinition(project_type, [])
        return [definition]
