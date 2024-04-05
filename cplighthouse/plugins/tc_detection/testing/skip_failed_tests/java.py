from typing import Generator, Iterable, Union

from tree_sitter import Node
from tree_sitter_languages import get_parser

from cplighthouse.core.plugins.tc_detectors import TCDetectorPlugin


def filter_nodes_by_type(node: Node, node_type: str) -> Generator[Node, None, None]:
    """
    Filter the children of a node by type. The generator will yield only the children
    of the given type.
    @param node: the tree node to filter the children
    @param node_type: the type of the nodes to filter
    @return: generator of nodes of the given type
    """
    for child in node.children:
        if child.type == node_type:
            yield child


def dfs_nodes_by_type(node: Node, node_type: str) -> Generator[Node, None, None]:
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
        if current_node.type == node_type:
            yield current_node
        else:
            stack.extend(current_node.children)


def bfs_nodes_by_cascading_types(nodes: Union[Node, Iterable[Node]], *node_types):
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
    current_nodes = [nodes] if isinstance(nodes, Node) else nodes
    for current_type in node_types:
        next_node_layer = []
        for current_node in current_nodes:
            next_node_layer.extend(filter_nodes_by_type(current_node, current_type))
        current_nodes = next_node_layer
    return current_nodes


def has_annotation(method: Node, *annotation_names: str) -> bool:
    cascading_types = ("modifiers", "marker_annotation", "identifier")
    for identifier in bfs_nodes_by_cascading_types(method, *cascading_types):
        for annotation_name in annotation_names:
            if identifier.text.decode() == annotation_name:
                return True
    return False


def has_import(node: Node, *import_strs: str) -> bool:
    cascading_types = ("import_declaration", "scoped_identifier")
    for identifier in bfs_nodes_by_cascading_types(node, *cascading_types):
        for import_str in import_strs:
            if import_str in identifier.text.decode():
                return True
    return False


def get_test_cases(node: Node) -> Generator[Node, None, None]:
    method_declarations = dfs_nodes_by_type(node, "method_declaration")
    for method in method_declarations:
        if has_annotation(method, "Test"):
            yield method


def get_classes_in_test_files(test_file: Node) -> Generator[Node, None, None]:
    if has_import(test_file, "org.junit", "junit.framework"):
        class_declarations = dfs_nodes_by_type(test_file, "class_declaration")
        for class_declaration in class_declarations:
            yield class_declaration


class JavaSkipFailedTestsDetector(TCDetectorPlugin):
    def __init__(self):
        super().__init__()
        self.parser = get_parser("java")

    def detect_tcs(self, source_code: str):
        tcs = []
        root = self.get_ast(source_code)
        for test_class in get_classes_in_test_files(root):
            if has_annotation(test_class, "Ignore"):
                tcs.append(test_class)
            else:
                for test_case in get_test_cases(test_class):
                    if has_annotation(test_case, "Ignore"):
                        tcs.append(test_case)
        return tcs

    def get_ast(self, source_code):
        source_tree = self.parser.parse(source_code.encode())
        root: Node = source_tree.root_node
        return root
