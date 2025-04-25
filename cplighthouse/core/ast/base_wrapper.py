from abc import ABC, abstractmethod
from copy import copy
from dataclasses import dataclass
from pathlib import Path
from typing import Generator, Iterable, List, Tuple, Union

from cplighthouse.core.abstract_layer import ChallengeInstance
from cplighthouse.core.technical_challenges import Challenge, Location


@dataclass(frozen=True)
class NodeType:
    """
    Class to represent a node type in the AST.
    Attributes:
        name (str): The name of the node type

    Examples:
        >>> foo = NodeType(name="modifiers")
        >>> foo
        NodeType(name='modifiers')
        >>> from dataclasses import asdict, FrozenInstanceError
        >>> asdict(foo)
        {'name': 'modifiers'}
        >>> bar = NodeType("marker_annotation")
        >>> bar == foo
        False
        >>> foo2 = NodeType(name="modifiers")
        >>> foo == foo2
        True
        >>> typo_foo = NodeType("modyfiers")
        >>> foo == typo_foo
        False
        >>> try:
        ...     foo.name = "will throw an error"
        ... except FrozenInstanceError as error:
        ...     print(error)
        cannot assign to field 'name'
    """

    name: str


@dataclass(init=False)
class CascadingNodeType:
    """
    Class to represent a lineage of types in the AST.
    Attributes:
        node_types (tuple[NodeType, ...]): The names of the types in the lineage

    Examples:
        >>> from pprint import pprint
        >>> from dataclasses import asdict
        >>> modifiers = NodeType("modifiers")
        >>> marker_annotation = NodeType("marker_annotation")
        >>> identifier = NodeType("identifier")
        >>> foo = CascadingNodeType(modifiers, marker_annotation, identifier)
        >>> pprint(foo)
        CascadingNodeType(node_types=(NodeType(name='modifiers'),
                                      NodeType(name='marker_annotation'),
                                      NodeType(name='identifier')))
        >>> pprint(asdict(foo))
        {'node_types': ({'name': 'modifiers'},
                        {'name': 'marker_annotation'},
                        {'name': 'identifier'})}
        >>> bep = CascadingNodeType("modifiers", "marker_annotation", "identifier")
        >>> pprint(bep)
        CascadingNodeType(node_types=(NodeType(name='modifiers'),
                                      NodeType(name='marker_annotation'),
                                      NodeType(name='identifier')))
        >>> for node_type in foo:
        ...     print(node_type)
        NodeType(name='modifiers')
        NodeType(name='marker_annotation')
        NodeType(name='identifier')
        >>> bar = CascadingNodeType(modifiers, marker_annotation)
        >>> bar == foo
        False
        >>> identical_foo = CascadingNodeType(modifiers, marker_annotation, identifier)
        >>> foo == identical_foo
        True
        >>> eq_modifiers = NodeType("modifiers")
        >>> equivalent_foo = CascadingNodeType(eq_modifiers, marker_annotation, identifier)
        >>> foo == equivalent_foo
        True
        >>> wrong_order_foo = CascadingNodeType(marker_annotation, modifiers, identifier)
        >>> foo == wrong_order_foo
        False
        >>> typo_modifiers = NodeType("modyfiers")
        >>> typo_foo = CascadingNodeType(typo_modifiers, marker_annotation, identifier)
        >>> foo == typo_foo
        False
    """

    node_types: tuple[NodeType, ...]

    def __init__(self, *node_types: Union[NodeType, str]):
        result_types: List[NodeType] = []
        for node_type in node_types:
            if isinstance(node_type, NodeType):
                result_types.append(node_type)
            else:
                result_types.append(NodeType(node_type))
        self.node_types = tuple(result_types)

    def __iter__(self):
        return iter(self.node_types)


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
    def is_type(self, node_type: NodeType) -> bool:
        """Return True if the node is of the given type"""

    @abstractmethod
    def text(self) -> str:
        """Return the text of the node"""

    @abstractmethod
    def get_starting_point(self) -> Tuple[int, int]:
        """
        Return the starting point of the node in the source code
        in the form (line, column)
        @return: tuple of line and column
        """

    @abstractmethod
    def challenge(self, challenge: Challenge, path: Path) -> ChallengeInstance:
        """
        Return the challenge instance for the node in the source code
        at the given path
        @return: the challenge instance
        """


class TreeSitterNodeAdapter(NodeAdapter):
    """
    Adapter for the nodes of the TreeSitter parser.
    """

    def get_children(self):
        for child in self.node.children:
            yield TreeSitterNodeAdapter(child)

    def is_type(self, node_type: NodeType):
        return self.node.type == node_type.name

    def text(self) -> str:
        return self.node.text.decode()

    def get_starting_point(self) -> Tuple[int, int]:
        line, column = self.node.start_point
        return line, column

    def challenge(self, challenge: Challenge, path: Path) -> ChallengeInstance:
        line, column = self.get_starting_point()
        location = Location(path, line, column)
        challenge = ChallengeInstance(challenge, location)
        return challenge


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


@dataclass
class ASTConfiguration:
    """
    Class to configure the AST analyzer.

    This class is a base class for the configuration of the AST analyzer. It is used to group
    the configuration options of the AST analyzer. The configuration options are specific to
    each AST analyzer and are used to customize the behavior of the analyzer. The attributes
    of this class are used to control how the AST analyzer will navigate the AST of the source.

    annotation_cascading_types (for example) will be used to find annotations in the AST
    (annotations can be referred to by other names like decorators, are constructs used by many
    programming languages and frameworks to provide metadata or metabehavior to classes,
    objects, methods, functions, etc.). The annotation_cascading_types attribute is a lineage
    of types that the AST analyzer will follow to find annotations of interest. For example,
    using tree-sitter to parse a Java code, the lineage to find annotations in a method could be
    'method_declaration' -> 'modifiers' -> 'marker_annotation' -> 'identifier'. The AST analyzer
    should follow this lineage to find the annotations in the AST.

    Attributes:
        annotation_cascading_types (Tuple[CascadingNodeType, ...]): lineages to find annotations
        import_cascading_types (Tuple[CascadingNodeType, ...]): lineages of types to find import
        method_or_function_types (Tuple[NodeType, ...]): specific types to find routines
        class_types (Tuple[NodeType, ...]): specific types to find a class

    Examples:
        >>> from pprint import pprint
        >>> markers = CascadingNodeType("modifiers", "marker_annotation", "identifier")
        >>> markers_tuple = (markers,)
        >>> import_type = (CascadingNodeType("import_declaration", "scoped_identifier"),)
        >>> method_type = (NodeType("method_declaration"),)
        >>> class_type = (NodeType("class_declaration"),)
        >>> config1 = ASTConfiguration(
        ...     annotation_cascading_types=markers_tuple,
        ...     import_cascading_types=import_type,
        ...     method_or_function_types=method_type,
        ...     class_types=class_type,
        ... )
        >>> pprint(config1, depth=1)
        ASTConfiguration(annotation_cascading_types=(...,),
                         import_cascading_types=(...,),
                         method_or_function_types=(...,),
                         class_types=(...,))
        >>> pprint(config1.annotation_cascading_types)
        (CascadingNodeType(node_types=(NodeType(name='modifiers'),
                                       NodeType(name='marker_annotation'),
                                       NodeType(name='identifier'))),)
        >>> pprint(config1.annotation_cascading_types[0])
        CascadingNodeType(node_types=(NodeType(name='modifiers'),
                                      NodeType(name='marker_annotation'),
                                      NodeType(name='identifier')))
        >>> annotations = CascadingNodeType("modifiers", "annotation", "identifier")
        >>> annotations_tuple = (markers, annotations) # different annotations lineages
        >>> config2 = ASTConfiguration(
        ...     annotation_cascading_types=annotations_tuple,
        ...     import_cascading_types=import_type,
        ...     method_or_function_types=method_type,
        ...     class_types=class_type,
        ... )
        >>> pprint(config2.annotation_cascading_types)
        (CascadingNodeType(node_types=(NodeType(name='modifiers'),
                                       NodeType(name='marker_annotation'),
                                       NodeType(name='identifier'))),
         CascadingNodeType(node_types=(NodeType(name='modifiers'),
                                       NodeType(name='annotation'),
                                       NodeType(name='identifier'))))
        >>> pprint(config2.annotation_cascading_types[0])
        CascadingNodeType(node_types=(NodeType(name='modifiers'),
                                      NodeType(name='marker_annotation'),
                                      NodeType(name='identifier')))
        >>> pprint(config2.annotation_cascading_types[1])
        CascadingNodeType(node_types=(NodeType(name='modifiers'),
                                      NodeType(name='annotation'),
                                      NodeType(name='identifier')))
    """

    annotation_cascading_types: Tuple[CascadingNodeType, ...]
    import_cascading_types: Tuple[CascadingNodeType, ...]
    method_or_function_types: Tuple[NodeType, ...]
    class_types: Tuple[NodeType, ...]


@dataclass
class TestASTConfiguration(ASTConfiguration):
    """
    Class to configure the Test AST analyzer for specific nodes on test source codes.
    Attributes:
        test_annotation_types (Tuple[NodeType, ...]): specific types to find tests
        test_import_types (Tuple[NodeType, ...]): specific types to find imports
        test_call_expression_types (Tuple[NodeType, ...]): specific types to find
        tests function calls
    Examples:
        >>> from pprint import pprint
        >>> test_annotation = (NodeType("Test"),)
        >>> test_imports = (NodeType("org.junit"), NodeType("junit.framework"))
        >>> ast_config = ASTConfiguration(
        ...        annotation_cascading_types=(
        ...            CascadingNodeType("modifiers", "annotation", "identifier"),
        ...        ),
        ...        import_cascading_types=(
        ...            CascadingNodeType("import_declaration", "scoped_identifier"),
        ...        ),
        ...        method_or_function_types=(NodeType("method_declaration"),),
        ...        class_types=(NodeType("class_declaration"),)
        ... )
        >>> test_call_expression_types = ()
        >>> test_config = TestASTConfiguration.factory(
        ...     ast_config, test_annotation, test_imports, test_call_expression_types
        ... )
        >>> pprint(test_config, depth=1)
        TestASTConfiguration(annotation_cascading_types=(...),
                             import_cascading_types=(...,),
                             method_or_function_types=(...,),
                             class_types=(...,),
                             test_annotation_types=(...,),
                             test_import_types=(...))
        >>> pprint(test_config.test_annotation_types[0])
        NodeType(name='Test')
        >>> pprint(test_config.test_import_types)
        (NodeType(name='org.junit'), NodeType(name='junit.framework'))
    """

    test_annotation_types: Tuple[NodeType, ...]
    test_import_types: Tuple[NodeType, ...]
    test_call_expression_types: Tuple[NodeType, ...]

    @classmethod
    def factory(
        cls,
        ast_config: ASTConfiguration,
        test_annotation_types,
        test_import_types,
        test_call_expression_types,
    ):
        ast_configuration = copy(ast_config.__dict__)
        ast_configuration["test_annotation_types"] = test_annotation_types
        ast_configuration["test_import_types"] = test_import_types
        ast_configuration["test_call_expression_types"] = test_call_expression_types
        return cls(**ast_configuration)


class ASTAnalyzer:
    """
    Class to analyze the AST of Java source code.
    """

    def __init__(self, ast_adapter: ASTAdapter, ast_config: ASTConfiguration):
        self.root_node = None
        self.ast_adapter = ast_adapter
        self.ast_config = ast_config

    def parse(self, source_code: str):
        self.root_node = self.ast_adapter.get_ast_root_node(source_code)
        return self.root_node

    @staticmethod
    def filter_nodes_by_type(
        node: NodeAdapter, node_type: NodeType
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
        node: NodeAdapter, node_type: NodeType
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
        self,
        nodes: Union[NodeAdapter, Iterable[NodeAdapter]],
        node_types: CascadingNodeType,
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
        for node_type in self.ast_config.annotation_cascading_types:
            for identifier in self.bfs_nodes_by_cascading_types(method, node_type):
                for annotation_name in annotation_names:
                    if identifier.text() == annotation_name:
                        return True
        return False

    def has_function_call(self, method: NodeAdapter, *call_expression: str) -> bool:
        for node_type in self.ast_config.method_or_function_types:
            if isinstance(node_type, CascadingNodeType):
                for identifier in self.bfs_nodes_by_cascading_types(method, node_type):
                    for expression in call_expression:
                        if identifier.text() == expression or self.has_prefix(
                            identifier, expression
                        ):
                            return True
        return False

    def has_prefix(
        self,
        method: NodeAdapter,
        *prefixes,
    ):
        for preffix in prefixes:
            if method.text().startswith(preffix):
                return True
        return False

    def has_import(self, node: NodeAdapter, *import_strs: str) -> bool:
        for node_type in self.ast_config.import_cascading_types:
            for identifier in self.bfs_nodes_by_cascading_types(node, node_type):
                for import_str in import_strs:
                    if import_str in identifier.text():
                        return True
        return False

    def find_nested_functions(self, node: NodeAdapter):
        stack = []
        functions_node_types = [
            function_node_type
            for function_node_type in self.ast_config.method_or_function_types
            if isinstance(function_node_type, NodeType)
        ]

        stack.extend(self.fetch_functions_by_node_type(node, functions_node_types))
        while stack:
            node = stack.pop()
            for child in node.get_children():
                stack.extend(
                    self.fetch_functions_by_node_type(child, functions_node_types)
                )
            yield node

    def fetch_functions_by_node_type(self, node, valid_function_types):
        return [
            function
            for function_node_type in valid_function_types
            for function in self.dfs_nodes_by_type(node, function_node_type)
        ]


class TestASTAnalyzer(ASTAnalyzer):
    """
    Class to analyze the AST of test source codes.
    """

    def is_test_file(self, file_path: Path):
        test_file_config = {
            "jest": {"prefixes": None, "suffixes": [[".test", ".js"]], "folder": None},
            "mocha": {"prefixes": None, "suffixes": [[".js"]], "folder": ["test"]},
            "jasmine": {
                "prefixes": None,
                "suffixes": [[".spec", ".js"]],
                "folder": ["spec"],
            },
            "pytest": {
                "prefixes": ["test"],
                "suffixes": [[".py"]],
                "folder": ["tests", "test"],
            },
        }
        for config in test_file_config.values():
            has_valid_folder = (
                config["folder"] is None or file_path.parent.name in config["folder"]
            )
            has_valid_suffix = file_path.suffixes in config["suffixes"]
            has_valid_preffix = config["prefixes"] is None or any(
                file_path.name.startswith(prefix) for prefix in config["prefixes"]
            )
            if has_valid_folder and has_valid_preffix and has_valid_suffix:
                return True
        return False

    def get_function_in_test_file(self) -> Generator[NodeAdapter, None, None]:
        test_function_call_names = [
            function_call.name
            for function_call in self.ast_config.test_call_expression_types
        ]
        for function_call in self.find_nested_functions(self.root_node):
            if self.has_function_call(function_call, *test_function_call_names):
                yield function_call

    def get_test_cases(self, node: NodeAdapter) -> Generator[NodeAdapter, None, None]:
        test_annotation_names = [
            annotation.name for annotation in self.ast_config.test_annotation_types
        ]
        for method_declaration_type in self.ast_config.method_or_function_types:
            method_declarations = self.dfs_nodes_by_type(node, method_declaration_type)
            for method in method_declarations:
                if self.has_annotation(method, *test_annotation_names):
                    yield method

    def get_classes_in_test_files(self) -> Generator[NodeAdapter, None, None]:
        test_imports = [
            import_type.name for import_type in self.ast_config.test_import_types
        ]
        for class_declaration_type in self.ast_config.class_types:
            if self.has_import(self.root_node, *test_imports):
                class_declarations = self.dfs_nodes_by_type(
                    self.root_node, class_declaration_type
                )
                for class_declaration in class_declarations:
                    yield class_declaration
