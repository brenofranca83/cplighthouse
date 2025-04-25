import logging
from pathlib import Path
from typing import Generator

from cplighthouse.core.abstract_layer import ProjectData
from cplighthouse.core.build_systems.gradle import Gradle
from cplighthouse.core.build_systems.maven import Maven
from cplighthouse.core.exceptions import CPLightHouseException
from cplighthouse.core.plugins.stack_identifiers import (
    SimpleFilesAndFoldersIdentifierPlugin,
)

logger = logging.getLogger(__name__)


class JavaIdentifierPlugin(SimpleFilesAndFoldersIdentifierPlugin):
    """Identifies Java projects"""

    NAME, VERSION = "java", ">=8"
    BUILD_DESCRIPTORS = ["pom.xml"]
    SOURCE_EXTENSIONS = ["java"]

    def load_metadata_object(self, path: Path) -> Generator[ProjectData, None, None]:
        pom_xml_content = path.read_text(encoding="UTF-8")
        build_object = Maven(
            path=path,
            source_folders=[path.parent],
            content=pom_xml_content,
        )
        yield build_object


class GradleJavaIdentifierPlugin(SimpleFilesAndFoldersIdentifierPlugin):
    """Identifies Java projects that use gradle"""

    NAME, VERSION = "java", ">=8"
    BUILD_DESCRIPTORS = [
        "gradle-wrapper.jar",
    ]
    SOURCE_EXTENSIONS = ["java"]

    def load_metadata_object(self, path: Path) -> Generator[ProjectData, None, None]:
        root_path = self.get_project_root(path)
        try:
            build_object = Gradle(
                path=root_path,
                source_folders=[root_path],
            )
            yield build_object
        except CPLightHouseException as exc:
            plugin_name = self.__class__.__name__
            project_path = root_path
            exception_name = exc.__class__.__name__
            error_message = (
                "Plugin (%s) raised a regular exception while identifying stack in "
                "Project %s"
                "\n%s: %s"
            )
            logger.error(error_message, plugin_name, project_path, exception_name, exc)
            raise exc

    def get_project_root(self, path):
        return path.parents[
            2
        ]  # find root path by navigating up from gradle-wrapper.jar
