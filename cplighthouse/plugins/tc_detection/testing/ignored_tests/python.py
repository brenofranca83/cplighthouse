from typing import List

from cplighthouse.core.abstract_layer import Dependency, ProjectType, StackDefinition
from cplighthouse.core.ast.base_wrapper import (
    NodeType,
    TestASTAnalyzer,
    TestASTConfiguration,
)
from cplighthouse.core.ast.python_wrapper import (
    PythonTreeSitterASTAdapter,
    python_ast_config,
)
from cplighthouse.plugins.tc_detection.testing.ignored_tests.base import (
    IgnoredTestsDetector,
)


class PytestIgnoredTestDetector(IgnoredTestsDetector):
    """
    Detect test cases that are ignored in Pytest source code
    """

    @property
    def stacks(self) -> List[StackDefinition]:
        project_type = ProjectType(
            name="python",
            version=">=3",
            source_file_extensions=["py"],
            metadata_file_extensions=["toml"],
        )
        # TODO check the pytest compatible versions
        dependencies = [Dependency(name="pytest", version="^7")]
        definition = StackDefinition(project_type, dependencies)
        return [definition]

    @property
    def skip_indicators(self):
        return ("skip",)

    def build_ast_analyzer(self) -> TestASTAnalyzer:
        python_ast = PythonTreeSitterASTAdapter()
        pytest_python_ast_config = TestASTConfiguration.factory(
            python_ast_config,
            test_annotation_types=(NodeType("test"),),
            test_import_types=(NodeType("pytest"),),
            test_call_expression_types=(NodeType("test"),),
        )
        ast_analyzer = TestASTAnalyzer(
            ast_adapter=python_ast, ast_config=pytest_python_ast_config
        )
        return ast_analyzer
