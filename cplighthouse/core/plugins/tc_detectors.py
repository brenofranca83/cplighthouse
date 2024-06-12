from abc import abstractmethod
from typing import Generator, List

from cplighthouse.core.abstract_layer import (
    Challenge,
    ChallengeInstance,
    Resource,
    SourceFile,
    StackDefinition,
)
from cplighthouse.core.plugins.base import Plugin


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


class TCDetectionProcessPlugin(Plugin):

    @abstractmethod
    def process_started(self, resource: Resource):
        """Process started"""

    @abstractmethod
    def tc_detection_started(self, plugin, resource: Resource):
        """TC detection started"""

    @abstractmethod
    def tc_project_detection_started(self, plugin, project, resource: Resource):
        """TC detection started for a project"""

    @abstractmethod
    def tc_detected(self, tc, plugin, project, resource: Resource):
        """TC detected"""

    @abstractmethod
    def tc_project_detection_ended(self, plugin, project, resource: Resource):
        """TC detection ended for a project"""

    @abstractmethod
    def tc_project_detection_failed(self, plugin, project, resource: Resource):
        """TC detection failed for a project"""

    @abstractmethod
    def tc_detection_ended(self, plugin, resource: Resource):
        """TC detection ended"""

    @abstractmethod
    def tc_detection_failed(self, plugin, resource: Resource):
        """TC detection failed"""

    @abstractmethod
    def process_ended(self, resource: Resource):
        """Process finished"""

    @abstractmethod
    def process_failed(self, resource: Resource):
        """Process failed"""

    @abstractmethod
    def process_skipped(self, resource: Resource):
        """Process skipped"""
