from antlr_grammar_use import parse_code
import pathlib


def get_tree(code, parser, lexer):
    parser = parse_code(code, parser, lexer)
    tree = parser.compilation_unit()
    return tree


def get_csharp_files_generator(project_path: str):
    path = pathlib.Path(project_path)
    csharp_files = path.glob("*.cs")
    return csharp_files
