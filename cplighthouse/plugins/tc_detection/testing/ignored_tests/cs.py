from typing import List

from cplighthouse.core.abstract_layer import Dependency, ProjectType, StackDefinition
from cplighthouse.core.ast.base_wrapper import (
    NodeType,
    TestASTAnalyzer,
    TestASTConfiguration,
)
from cplighthouse.core.ast.cs_wrapper import CSTreeSitterASTAdapter, cs_ast_config
from cplighthouse.plugins.tc_detection.testing.ignored_tests.base import (
    IgnoredTestsDetector,
)


class CSIgnoredTestDetector(IgnoredTestsDetector):
    """
    Detect test cases that are ignored in MSTest source code
    """

    @property
    def stacks(self) -> List[StackDefinition]:
        project_type = ProjectType(
            name="csproj",
            version=">=1",
            source_file_extensions=["cs"],
            metadata_file_names=["*"],
        )
        mstest_dependencies = [
            Dependency(
                name="MSTest.TestFramework",
                version="^1.0.0",
            ),
        ]
        xunit_dependencies = [
            Dependency(
                name="NUnit",
                version="^1.0.0",
            ),
        ]
        nunit_dependencies = [
            Dependency(
                name="xunit",
                version="^1.0.0",
            ),
        ]
        mstest_definition = StackDefinition(project_type, mstest_dependencies)
        xunit_definition = StackDefinition(project_type, xunit_dependencies)
        nunit_definition = StackDefinition(project_type, nunit_dependencies)
        return [mstest_definition, xunit_definition, nunit_definition]

    @property
    def skip_indicators(self):
        return ("Ignore", "Skip")

    def build_ast_analyzer(self) -> TestASTAnalyzer:
        cs_ast = CSTreeSitterASTAdapter()
        mstest_cs_ast_config = TestASTConfiguration.factory(
            cs_ast_config,
            test_annotation_types=(
                NodeType("TestMethod"),
                NodeType("Test"),
                NodeType("TestCase"),
                NodeType("Fact"),
                NodeType("Theory"),
            ),
            test_import_types=(
                NodeType("Microsoft.VisualStudio.TestTools.UnitTesting"),
                NodeType("NUnit.Framework"),
                NodeType("Xunit"),
            ),
        )
        ast_analyzer = TestASTAnalyzer(
            ast_adapter=cs_ast, ast_config=mstest_cs_ast_config
        )
        return ast_analyzer
