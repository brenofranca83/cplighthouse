from tree_sitter_languages import get_parser

from cplighthouse.core.ast.base_wrapper import (
    ASTConfiguration,
    CascadingNodeType,
    NodeType,
    TreeSitterASTAdapter,
)

JAVA_PARSER = get_parser("java")


class JavaTreeSitterASTAdapter(TreeSitterASTAdapter):
    """
    Adapter for the Java TreeSitter parser.
    """

    @property
    def ast_engine(self):
        return JAVA_PARSER


java_ast_config = ASTConfiguration(
    annotation_cascading_types=(
        CascadingNodeType("modifiers", "marker_annotation", "identifier"),
        CascadingNodeType("modifiers", "annotation", "identifier"),
    ),
    import_cascading_types=(
        CascadingNodeType("import_declaration", "scoped_identifier"),
    ),
    method_or_function_types=(NodeType("method_declaration"),),
    class_types=(NodeType("class_declaration"),),
)
