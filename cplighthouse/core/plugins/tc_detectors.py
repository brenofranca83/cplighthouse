from abc import abstractmethod

from cplighthouse.core.abstract_layer import Resource
from cplighthouse.core.plugins.base import Plugin


class TCDetectorPlugin(Plugin):

    @abstractmethod
    def detect_tcs(self, source_code: str):
        """Return the TC of the TC detector plugin"""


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
