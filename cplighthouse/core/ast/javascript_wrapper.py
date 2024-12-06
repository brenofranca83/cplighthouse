from tree_sitter_languages import get_parser

from cplighthouse.core.ast.base_wrapper import (
    ASTConfiguration,
    CascadingNodeType,
    TreeSitterASTAdapter,
)

JAVASCRIPT_PARSER = get_parser("javascript")


class JavaScriptTreeSitterASTAdapter(TreeSitterASTAdapter):
    """
    Adapter for the JavaScript TreeSitter parser.
    """

    @property
    def ast_engine(self):
        return JAVASCRIPT_PARSER


javascript_ast_config = ASTConfiguration(
    annotation_cascading_types=(),
    import_cascading_types=(),
    method_or_function_types=(
        CascadingNodeType("property_identifier"),
        CascadingNodeType("identifier"),
        CascadingNodeType(
            "expression_statement",
            "call_expression",
        ),
        CascadingNodeType(
            "expression_statement",
            "call_expression",
            "member_expression",
        ),
    ),
    class_types=(),
)
