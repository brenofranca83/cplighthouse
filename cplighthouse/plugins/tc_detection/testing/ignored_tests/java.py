from typing import List

from cplighthouse.core.abstract_layer import Dependency, ProjectType, StackDefinition
from cplighthouse.core.ast.base_wrapper import (
    NodeType,
    TestASTAnalyzer,
    TestASTConfiguration,
)
from cplighthouse.core.ast.java_wrapper import JavaTreeSitterASTAdapter, java_ast_config
from cplighthouse.plugins.tc_detection.testing.ignored_tests.base import (
    IgnoredTestsDetector,
)


class Junit4IgnoredTestsDetector(IgnoredTestsDetector):
    """
    Detect test cases that are ignored in Junit4 source code
    """

    @property
    def stacks(self) -> List[StackDefinition]:
        project_type = ProjectType(
            name="java",
            version=">=8",
            source_file_extensions=["java"],
            metadata_file_names=["*"],
        )
        dependencies = [Dependency(name="junit", version="^4.0.0")]
        definition = StackDefinition(project_type, dependencies)
        return [definition]

    @property
    def skip_indicators(self):
        return ("Ignore",)

    def build_ast_analyzer(self) -> TestASTAnalyzer:
        java_ast = JavaTreeSitterASTAdapter()
        junit4_java_ast_config = TestASTConfiguration.factory(
            java_ast_config,
            test_annotation_types=(NodeType("Test"),),
            test_call_expression_types=(),
            test_import_types=(NodeType("org.junit"), NodeType("junit.framework")),
        )
        ast_analyzer = TestASTAnalyzer(
            ast_adapter=java_ast, ast_config=junit4_java_ast_config
        )
        return ast_analyzer


class Junit5IgnoredTestsDetector(IgnoredTestsDetector):
    """
    Detect test cases that are ignored in Junit5 source code
    """

    @property
    def stacks(self) -> List[StackDefinition]:
        project_type = ProjectType(
            name="java",
            version=">=8",
            source_file_extensions=["java"],
            metadata_file_names=["*"],
        )
        dependencies = [Dependency(name="junit", version="^5.0.0")]
        definition = StackDefinition(project_type, dependencies)
        return [definition]

    @property
    def skip_indicators(self):
        return "Ignore", "Disabled"

    def build_ast_analyzer(self) -> TestASTAnalyzer:
        java_ast = JavaTreeSitterASTAdapter()
        junit4_java_ast_config = TestASTConfiguration.factory(
            java_ast_config,
            test_annotation_types=(NodeType("Test"),),
            test_call_expression_types=(),
            test_import_types=(
                NodeType("org.junit"),
                NodeType("junit.framework"),
                NodeType("org.junit.jupiter"),
            ),
        )
        ast_analyzer = TestASTAnalyzer(
            ast_adapter=java_ast, ast_config=junit4_java_ast_config
        )
        return ast_analyzer
