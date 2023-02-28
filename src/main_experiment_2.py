import pathlib
import sys

from antlr_grammar_use import get_csharp_parser_listener, get_parser_lexer, parse_code

def get_tree(code, parser, lexer):
    parser = parse_code(code, parser, lexer)
    tree = parser.compilation_unit()
    return tree


def get_csharp_files_generator(project_path: str):
    path = pathlib.Path(project_path)
    csharp_files = path.glob("*.cs")
    return csharp_files


def parse_all_csharp_files(project_path: str):
    csharp_files = get_csharp_files_generator(project_path)
    clparser, cllexer = get_parser_lexer("C#")
    for source_file in csharp_files:
        with open(source_file) as file:
            code = file.read()
        tree = get_tree(code, clparser, cllexer)
        tree_str = get_csharp_parser_listener(tree, clparser)


# command line should be like
# python main_experiment_2.py /path/to/project
if __name__ == "__main__":
    parse_all_csharp_files(f"{sys.argv[1]}")
