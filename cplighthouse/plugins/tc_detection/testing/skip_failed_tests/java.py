from typing import Generator, List

from tree_sitter import Node
from tree_sitter_languages import get_parser

from cplighthouse.core.plugins.tc_detectors import TCDetectorPlugin


def filter_nodes_by_type(node: Node, node_type: str) -> Generator[Node, None, None]:
    for child in node.children:
        if child.type == node_type:
            yield child


def depth_search_nodes_by_type(
    node: Node, node_type: str
) -> Generator[Node, None, None]:
    stack = [node]
    while stack:
        current_node = stack.pop()
        if current_node.type == node_type:
            yield current_node
        else:
            stack.extend(current_node.children)


def has_annotation(method: Node, annotation_name: str) -> bool:
    [modifiers] = filter_nodes_by_type(method, "modifiers")
    for annotation in filter_nodes_by_type(modifiers, "marker_annotation"):
        for identifier in filter_nodes_by_type(annotation, "identifier"):
            if identifier.text.decode() == annotation_name:
                return True
    return False


def has_import(node: Node, import_str: str) -> bool:
    for import_node in filter_nodes_by_type(node, "import_declaration"):
        for identifier in filter_nodes_by_type(import_node, "scoped_identifier"):
            if import_str in identifier.text.decode():
                return True
    return False


def has_any_import(node: Node, import_cadidates: List[str]) -> bool:
    for import_candidate in import_cadidates:
        if has_import(node, import_candidate):
            return True
    return False


def get_test_cases(test_file: Node) -> Generator[Node, None, None]:
    supported_junit_imports = ["org.junit", "junit.framework"]
    if has_any_import(test_file, supported_junit_imports):
        method_declarations = depth_search_nodes_by_type(
            test_file, "method_declaration"
        )
        for method in method_declarations:
            if has_annotation(method, "Test"):
                yield method


class JavaSkipFailedTestsDetector(TCDetectorPlugin):
    def __init__(self):
        super().__init__()
        self.parser = get_parser("java")

    def detect_tcs(self, source_code: str):
        tcs = []
        root = self.get_ast(source_code)
        for test_case in get_test_cases(root):
            if has_annotation(test_case, "Ignore"):
                tcs.append(test_case)
        return tcs

    def get_ast(self, source_code):
        source_tree = self.parser.parse(source_code.encode())
        root: Node = source_tree.root_node
        return root
