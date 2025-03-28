from tree_sitter_languages import get_parser

from cplighthouse.core.ast.base_wrapper import (
    ASTConfiguration,
    CascadingNodeType,
    NodeType,
    TreeSitterASTAdapter,
)

PYTHON_PARSER = get_parser("python")


class PythonTreeSitterASTAdapter(TreeSitterASTAdapter):
    """
    Adapter for the Python TreeSitter parser.
    """

    @property
    def ast_engine(self):
        return PYTHON_PARSER


python_ast_config = ASTConfiguration(
    annotation_cascading_types=(
        CascadingNodeType("decorator", "call", "attribute", "identifier"),
    ),
    import_cascading_types=(
        CascadingNodeType("import_statement", "dotted_name", "identifier"),
    ),
    method_or_function_types=(NodeType("function_definition"),),
    class_types=(NodeType("class_definition"),),
)
