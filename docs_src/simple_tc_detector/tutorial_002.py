from typing import Generator, List

from cplighthouse.core.abstract_layer import (
    ChallengeInstance,
    Dependency,
    ProjectType,
    SourceFile,
    StackDefinition,
)
from cplighthouse.core.technical_challenges import Challenge
from cplighthouse.plugins.tc_detection.testing.ignored_tests.base import (
    IgnoredTestsDetector,
)


class ExampleSimpleTCDetector(IgnoredTestsDetector):

    @property
    def stacks(self) -> List[StackDefinition]:
        project_type = ProjectType(  # (1)
            name="java",
            version=">=8",
            source_file_extensions=["java"],
            metadata_file_names=["*"],
        )
        dependencies = [Dependency(name="junit", version="^5.0.0")]  # (2)
        definition = StackDefinition(project_type, dependencies)
        return [definition]

    def detect_tcs(self, file: SourceFile) -> Generator[ChallengeInstance, None, None]:
        challenge = Challenge.IGNORED_TEST  # (1)

        # **Detection Logic:**
        # Here, you would implement the actual TCS detection algorithm.

        # **Conditional Block:** (2)
        # --
        challenge_instance = ChallengeInstance(  # (3)
            challenge, location=file.path, message=""
        )
        yield challenge_instance
        # --
