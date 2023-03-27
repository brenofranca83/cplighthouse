import pathlib
from time import time

from .csharp_antlr4_implementations.antlr_grammar_use import (
    get_csharp_parser_listener,
    get_parser_lexer,
    parse_code,
)


def log_time_decorator(func):
    def wrapper(*args, **kwargs):
        start = time()
        result = func(*args, **kwargs)
        end = time()
        print(f"Time: {func.__name__} {end-start}")
        return result

    return wrapper


@log_time_decorator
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
    number_of_files = 0
    start = time()
    for source_file in csharp_files:
        with open(source_file, encoding="utf-8-sig") as file:
            code = file.read()
        print(f"File: {source_file}")
        tree = get_tree(code, clparser, cllexer)
        tree_str = get_csharp_parser_listener(tree, clparser)
        print(tree_str)
        number_of_files += 1
    end = time()
    print(f"Number of files: {number_of_files}")
    print(f"Total time: {end-start}")


def parse_csharp_file(source_file):
    clparser, cllexer = get_parser_lexer("C#")
    tree = get_tree(source_file, clparser, cllexer)
    tree_str = get_csharp_parser_listener(tree, clparser)
    return tree_str
