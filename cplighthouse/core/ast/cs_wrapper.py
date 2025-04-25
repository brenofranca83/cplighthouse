from tree_sitter_languages import get_parser

from cplighthouse.core.ast.base_wrapper import (
    ASTConfiguration,
    CascadingNodeType,
    NodeType,
    TreeSitterASTAdapter,
)

CS_PARSER = get_parser("c_sharp")


class CSTreeSitterASTAdapter(TreeSitterASTAdapter):
    """
    Adapter for the C# TreeSitter parser.
    """

    @property
    def ast_engine(self):
        return CS_PARSER


cs_ast_config = ASTConfiguration(
    annotation_cascading_types=(
        CascadingNodeType("attribute_list", "attribute", "identifier"),
        CascadingNodeType(
            "attribute_list",
            "attribute",
            "attribute_argument_list",
            "attribute_argument",
            "name_equals",
            "identifier",
        ),
    ),
    import_cascading_types=(
        CascadingNodeType("using_directive", "qualified_name"),
        CascadingNodeType("using_directive", "identifier"),
    ),
    method_or_function_types=(NodeType("method_declaration"),),
    class_types=(NodeType("class_declaration"),),
)
