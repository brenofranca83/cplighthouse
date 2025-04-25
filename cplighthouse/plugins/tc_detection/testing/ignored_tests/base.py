from abc import abstractmethod
from typing import Generator, List, Tuple

from cplighthouse.core.abstract_layer import ChallengeInstance, SourceFile
from cplighthouse.core.plugins.tc_detectors import TCDetectorPlugin
from cplighthouse.core.technical_challenges import Challenge


class IgnoredTestsDetector(TCDetectorPlugin):
    """
    Class to detect test cases that are ignored in Java source code.
    """

    def __init__(self):
        super().__init__()
        self.ast_analyzer = self.build_ast_analyzer()

    @property
    def challenges(self) -> List[Challenge]:
        return [Challenge.IGNORED_TEST]

    @property
    @abstractmethod
    def skip_indicators(self) -> Tuple[str, ...]:
        """
        Return the annotations that indicate that a test case should be skipped.
        """

    @abstractmethod
    def build_ast_analyzer(self):
        """
        Build the AST analyzer for the test cases.
        """

    def detect_tcs(self, file: SourceFile) -> Generator[ChallengeInstance, None, None]:
        challenge = Challenge.IGNORED_TEST
        self.ast_analyzer.parse(file.content)

        if self.ast_analyzer.is_test_file(file.path):
            for function_call in self.ast_analyzer.get_function_in_test_file():
                if self.ast_analyzer.has_function_call(
                    function_call, *self.skip_indicators
                ) or self.ast_analyzer.has_annotation(
                    function_call, *self.skip_indicators
                ):
                    challenge_instance = function_call.challenge(challenge, file.path)
                    yield challenge_instance

        for test_class in self.ast_analyzer.get_classes_in_test_files():
            if self.ast_analyzer.has_annotation(test_class, *self.skip_indicators):
                challenge_instance = test_class.challenge(challenge, file.path)
                yield challenge_instance
            else:
                for test_case in self.ast_analyzer.get_test_cases(test_class):
                    if self.ast_analyzer.has_annotation(
                        test_case, *self.skip_indicators
                    ):
                        challenge_instance = test_case.challenge(challenge, file.path)
                        yield challenge_instance
