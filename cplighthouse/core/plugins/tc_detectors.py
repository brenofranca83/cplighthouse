from abc import ABC, abstractmethod
from pathlib import Path
from typing import Generator, List, Union

from cplighthouse.core.abstract_layer import (
    Challenge,
    ChallengeInstance,
    ProjectMetadata,
    ProjectReport,
    Resource,
    SourceFile,
    StackDefinition,
)
from cplighthouse.core.plugins.base import MiddlewarePlugin, Plugin


class TCDetectorPlugin(Plugin):

    @property
    @abstractmethod
    def challenges(self) -> List[Challenge]:
        """Return the challenges the plugin can detect"""

    @property
    @abstractmethod
    def stacks(self) -> List[StackDefinition]:
        """Return the stacks supported by the TC detector plugin"""

    @abstractmethod
    def detect_tcs(self, file: SourceFile) -> Generator[ChallengeInstance, None, None]:
        """Return the TC instances in the source file"""

    def detect_tcs_in_projects(
        self, projects: List[ProjectMetadata]
    ) -> Generator[ProjectReport, None, None]:
        """Return the TC instances in all projects"""
        for project in projects:
            if report := self.detect_tcs_in_project(project):
                yield report

    def detect_tcs_in_project(
        self, project: ProjectMetadata
    ) -> Union[ProjectReport, None]:
        """Return the TC instances in the project"""
        challenges = set()
        for file in project.project_data.source_files:
            for challenge_instance in self.detect_tcs_in_file(file):
                challenges.add(challenge_instance)
        if challenges:
            project_report = ProjectReport(project, challenges)
        else:
            project_report = None
        return project_report

    def detect_tcs_in_file(
        self, source_file: Path
    ) -> Generator[ChallengeInstance, None, None]:
        """Return the TC instances in the source file"""
        source_code = source_file.read_text()
        file = SourceFile(source_file, source_code)
        yield from self.detect_tcs(file)


class ProjectLevelTCDetectorPlugin(TCDetectorPlugin, ABC):
    """
    This intermediate abstract class can be inherited from concrete plugins that do
    not need to implement TC detection at file level, but at a project level instead
    """

    def detect_tcs(self, file: SourceFile) -> Generator[ChallengeInstance, None, None]:
        pass


class TCDetectionProcessPlugin(MiddlewarePlugin):

    @abstractmethod
    def tc_projects_detection_started(self, plugin, projects, resource: Resource):
        """TC detection started for all projects"""

    @abstractmethod
    def tc_project_detection_started(self, plugin, project, resource: Resource):
        """TC detection started for a project"""

    @abstractmethod
    def tc_detected(self, tc, plugin, project, resource: Resource):
        """TC detected"""

    @abstractmethod
    def tc_project_detection_ended(
        self, plugin, project, project_report, resource: Resource
    ):
        """TC detection ended for a project"""

    @abstractmethod
    def tc_projects_detection_ended(self, plugin, projects, resource: Resource):
        """TC detection ended for all projects"""

    @abstractmethod
    def tc_project_detection_failed(self, plugin, project, resource: Resource):
        """TC detection failed for a project"""

    @abstractmethod
    def tc_detection_failed(self, plugin, resource: Resource):
        """TC detection failed"""

    @abstractmethod
    def process_failed(self, resource: Resource):
        """Process failed"""

    @abstractmethod
    def process_skipped(self, resource: Resource):
        """Process skipped"""


class SimpleTCDetectionProcessPlugin(TCDetectionProcessPlugin):

    def process_started(self, resource: Resource):
        """Process started"""

    def plugin_started(self, plugin, resource: Resource):
        """TC detection started"""

    def tc_projects_detection_started(self, plugin, projects, resource: Resource):
        """TC detection started for all projects"""

    def tc_project_detection_started(self, plugin, project, resource: Resource):
        """TC detection started for a project"""

    def tc_detected(self, tc, plugin, project, resource: Resource):
        """TC detected"""

    def tc_project_detection_ended(
        self, plugin, project, project_report, resource: Resource
    ):
        """TC detection ended for a project"""

    def tc_projects_detection_ended(self, plugin, projects, resource: Resource):
        """TC detection ended for all projects"""

    def tc_project_detection_failed(self, plugin, project, resource: Resource):
        """TC detection failed for a project"""

    def plugin_ended(self, plugin, resource: Resource):
        """TC detection ended"""

    def tc_detection_failed(self, plugin, resource: Resource):
        """TC detection failed"""

    def process_ended(self, resource: Resource):
        """Process finished"""

    def process_failed(self, resource: Resource):
        """Process failed"""

    def process_skipped(self, resource: Resource):
        """Process skipped"""
