from antlr_grammar_use import parse_code


def get_tree(code, parser, lexer):
    parser = parse_code(code, parser, lexer)
    tree = parser.compilation_unit()
    return tree
