from typing import List

from cplighthouse.core.abstract_layer import Dependency, ProjectType, StackDefinition
from cplighthouse.core.ast.base_wrapper import (
    NodeType,
    TestASTAnalyzer,
    TestASTConfiguration,
)
from cplighthouse.core.ast.javascript_wrapper import (
    JavaScriptTreeSitterASTAdapter,
    javascript_ast_config,
)
from cplighthouse.plugins.tc_detection.testing.ignored_tests.base import (
    IgnoredTestsDetector,
)


class JavaScriptIgnoredTestsDetector(IgnoredTestsDetector):
    """
    Detect test cases that are ignored in Jest source code
    """

    @property
    def stacks(self) -> List[StackDefinition]:
        project_type = ProjectType(
            name="javascript",
            version=">=1",
            source_file_extensions=["js"],
            metadata_file_names=["*"],
        )
        dependencies = [Dependency(name="jest", version="^1.0.0")]
        definition = StackDefinition(project_type, dependencies)
        return [definition]

    @property
    def skip_indicators(self):
        return ("skip", "xdescribe", "xit")

    def build_ast_analyzer(self) -> TestASTAnalyzer:
        javascript_ast = JavaScriptTreeSitterASTAdapter()
        js_test_frameworks_ast_config = TestASTConfiguration.factory(
            javascript_ast_config,
            test_annotation_types=(),
            test_call_expression_types=(
                NodeType("it"),
                NodeType("xit"),
                NodeType("ok"),
                NodeType("test"),
                NodeType("describe"),
                NodeType("xdescribe"),
                NodeType("suite"),
            ),
            test_import_types=(
                NodeType("jest"),
                NodeType("mocha"),
            ),
        )
        ast_analyzer = TestASTAnalyzer(
            ast_adapter=javascript_ast, ast_config=js_test_frameworks_ast_config
        )
        return ast_analyzer
