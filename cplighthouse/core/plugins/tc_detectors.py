from abc import abstractmethod

from cplighthouse.core.plugins.base import Plugin


class TCDetectorPlugin(Plugin):

    @abstractmethod
    def detect_tcs(self, source_code: str):
        """Return the TC of the TC detector plugin"""
