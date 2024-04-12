from abc import ABC, abstractmethod
from typing import Generator, Iterable, Union

from tree_sitter_languages import get_parser

from cplighthouse.core.plugins.tc_detectors import TCDetectorPlugin

JAVA_PARSER = get_parser("java")


class NodeAdapter(ABC):
    """
    Abstract class to adapt the nodes of an AST parser to a common interface.
    """

    def __init__(self, node):
        self.node = node

    @abstractmethod
    def get_children(self) -> Generator["NodeAdapter", None, None]:
        """Return the children of the node as a generator of NodeAdapter objects"""

    @abstractmethod
    def is_type(self, node_type: str) -> bool:
        """Return True if the node is of the given type"""

    @abstractmethod
    def text(self) -> str:
        """Return the text of the node"""


class TreeSitterNodeAdapter(NodeAdapter):
    """
    Adapter for the nodes of the TreeSitter parser.
    """

    def get_children(self):
        for child in self.node.children:
            yield TreeSitterNodeAdapter(child)

    def is_type(self, node_type: str):
        return self.node.type == node_type

    def text(self) -> str:
        return self.node.text.decode()


class ASTAdapter(ABC):
    """
    Abstract class to adapt the AST parsers to a common interface.
    """

    @property
    @abstractmethod
    def ast_engine(self):
        """Return the parser of the AST adapter"""

    @abstractmethod
    def get_ast_root_node(self, source_code: str) -> NodeAdapter:
        """Return the AST of the source code"""


class TreeSitterASTAdapter(ASTAdapter):
    """
    Adapter for the TreeSitter parser.
    """

    def get_ast_root_node(self, source_code: str) -> NodeAdapter:
        source_tree = self.ast_engine.parse(source_code.encode())
        root_node = TreeSitterNodeAdapter(source_tree.root_node)
        return root_node


class JavaTreeSitterASTAdapter(TreeSitterASTAdapter):
    """
    Adapter for the Java TreeSitter parser.
    """

    @property
    def ast_engine(self):
        return JAVA_PARSER


class ASTAnalyzer:
    """
    Class to analyze the AST of Java source code.
    """

    def __init__(self, source_code: str):
        self.source_code = source_code
        self.ast_adapter = JavaTreeSitterASTAdapter()
        self.root = self.ast_adapter.get_ast_root_node(source_code)

    @staticmethod
    def filter_nodes_by_type(
        node: NodeAdapter, node_type: str
    ) -> Generator[NodeAdapter, None, None]:
        """
        Filter the children of a node by type. The generator will yield only the children
        of the given type.
        @param node: the tree node to filter the children
        @param node_type: the type of the nodes to filter
        @return: generator of nodes of the given type
        """
        for child in node.get_children():
            if child.is_type(node_type):
                yield child

    @staticmethod
    def dfs_nodes_by_type(
        node: NodeAdapter, node_type: str
    ) -> Generator[NodeAdapter, None, None]:
        """
        Depth-first search for nodes of a given type.This generator will yield nodes
        of the given type in the order they are encountered in the graph. It does not
        guarantee that the nodes will be yielded in the order they appear in the source
        code. It does not try to traverse the whole tree, it stops searching a branch
        when it finds the first node of the given type - in other words, it does not
        look for the children of the nodes of the given type. In that sense, it is a
        'shallow' depth first search.
        @param node: the tree node to start the search.
        @param node_type: the type of the nodes to search for
        @return: generator of nodes of the given type
        """
        stack = [node]
        while stack:
            current_node = stack.pop()
            if current_node.is_type(node_type):
                yield current_node
            else:
                stack.extend(current_node.get_children())

    def bfs_nodes_by_cascading_types(
        self, nodes: Union[NodeAdapter, Iterable[NodeAdapter]], *node_types
    ) -> list[NodeAdapter]:
        """
        Breadth-first search for nodes of a given type, but following a specific lineage.
        Suppose you want to find all the nodes of type 'identifier' that are children of
        nodes of type 'modifiers' that are children of nodes of type 'method_declaration'.
        So the lineage of interest is 'method_declaration' -> 'modifiers' -> 'identifier'.
        So the node_types parameter should be a tuple with the strings like
        ('method_declaration', 'modifiers', 'identifier') representing the lineage. It does
        not guarantee that the nodes will be returned in the order they appear in the source,
        it does not try to traverse the whole tree, it considers the node types in the order
        they are given in the node_types parameter as layers in the tree. So it searches the
        tree layer by layer and stops when it finds the last node type in the lineage.
        @param nodes: the tree node or a list of tree nodes to start the search.
        @param node_types: a tuple of strings representing the lineage of node types
        @return: list of nodes of the last type in the lineage
        """
        current_nodes = [nodes] if isinstance(nodes, NodeAdapter) else list(nodes)
        for current_type in node_types:
            next_node_layer = []
            for current_node in current_nodes:
                next_node_layer.extend(
                    self.filter_nodes_by_type(current_node, current_type)
                )
            current_nodes = next_node_layer
        return current_nodes

    def has_annotation(self, method: NodeAdapter, *annotation_names: str) -> bool:
        cascading_types = ("modifiers", "marker_annotation", "identifier")
        for identifier in self.bfs_nodes_by_cascading_types(method, *cascading_types):
            for annotation_name in annotation_names:
                if identifier.text() == annotation_name:
                    return True
        return False

    def has_import(self, node: NodeAdapter, *import_strs: str) -> bool:
        cascading_types = ("import_declaration", "scoped_identifier")
        for identifier in self.bfs_nodes_by_cascading_types(node, *cascading_types):
            for import_str in import_strs:
                if import_str in identifier.text():
                    return True
        return False


class TestASTAnalyzer(ASTAnalyzer):
    """
    Class to analyze the AST of test source codes.
    """

    def get_test_cases(self, node: NodeAdapter) -> Generator[NodeAdapter, None, None]:
        method_declarations = self.dfs_nodes_by_type(node, "method_declaration")
        for method in method_declarations:
            if self.has_annotation(method, "Test"):
                yield method

    def get_classes_in_test_files(self) -> Generator[NodeAdapter, None, None]:
        if self.has_import(self.root, "org.junit", "junit.framework"):
            class_declarations = self.dfs_nodes_by_type(self.root, "class_declaration")
            for class_declaration in class_declarations:
                yield class_declaration


class JavaSkipFailedTestsDetector(TCDetectorPlugin):
    """
    Class to detect test cases that are skipped in Java source code.
    """

    def detect_tcs(self, source_code: str):
        source_code_analyzer = TestASTAnalyzer(source_code)
        tcs = []
        for test_class in source_code_analyzer.get_classes_in_test_files():
            if source_code_analyzer.has_annotation(test_class, "Ignore"):
                tcs.append(test_class)
            else:
                for test_case in source_code_analyzer.get_test_cases(test_class):
                    if source_code_analyzer.has_annotation(test_case, "Ignore"):
                        tcs.append(test_case)
        return tcs
