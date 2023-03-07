"""
@file
@brief Use grammar
This module requires `antlr4-python3-runtime <https://pypi.python.org/pypi/antlr4-python3-runtime/>`_.
"""
import os

from antlr4 import CommonTokenStream, FileStream, InputStream, ParseTreeWalker

from .CSharpParserListener import CSharpParserListener
from .teste_listener import TestStringListener
from .tree_graph_listener import TreeGraphListener
from .tree_string_listener import TreeStringListener


def get_parser_lexer(language):
    """
    Returns two classes, a parser and a lexer from :epkg:`antlr4`.

    @param      language    to analyse
    @return                 Parser, Lexer
    """
    try:
        if language == "C#" or language == "CSharp":
            from .CSharpLexer import CSharpLexer
            from .CSharpParser import CSharpParser

            return CSharpParser, CSharpLexer
        else:
            folder = os.path.dirname(__file__)
            if folder == "":
                folder = "."
            files = os.listdir(folder)
            raise ImportError(
                "unable to import parsers for language: "
                + language
                + "\navailable files:\n{0}".format("\n".join(files))
            )
    except ImportError as e:
        folder = os.path.dirname(__file__)
        if folder == "":
            folder = "."
        files = os.listdir(folder)
        raise ImportError(
            "unable to import parsers for language: "
            + language
            + "\navailable files:\n{0}".format("\n".join(files))
        ) from e


def parse_code(code, class_parser, class_lexer):
    """
    Parses a code and returns a tree.

    @param      code                code to parse
    @param      class_parser        parser
    @param      class_lexer         lexer
    @return                         parsed code
    """
    if isinstance(code, str):
        # we assume it is a string
        code = InputStream(code)
    else:
        code = FileStream(code)

    lexer = class_lexer(code)
    stream = CommonTokenStream(lexer)
    parser = class_parser(stream)
    return parser


def get_tree_string(tree, parser, format=TreeStringListener):
    """
    Returns a string which shows the parsed tree.

    @param      tree        from @see fn parse_code
    @param      parser      the parser used to build the tree, output of @see fn parse_code
    @param      format      None or a class `ParseTreeListener <https://github.com/antlr/antlr4-python3/blob/master/src/antlr4/tree/Tree.py>`_
    @return                 string
    """
    if format is None:
        return tree.toStringTree()
    else:
        walker = ParseTreeWalker()
        listen = format(parser)
        walker.walk(listen, tree)
        return str(listen)


def get_tree_teste(tree, parser, format=TestStringListener):
    """
    Returns a string which shows the parsed tree.

    @param      tree        from @see fn parse_code
    @param      parser      the parser used to build the tree, output of @see fn parse_code
    @param      format      None or a class `ParseTreeListener <https://github.com/antlr/antlr4-python3/blob/master/src/antlr4/tree/Tree.py>`_
    @return                 string
    """
    if format is None:
        return tree.toStringTree()
    else:
        walker = ParseTreeWalker()
        listen = format(parser)
        walker.walk(listen, tree)
        return str(listen)


def get_csharp_parser_listener(tree, parser):
    walker = ParseTreeWalker()
    listen = CSharpParserListener()
    walker.walk(listen, tree)
    return str(listen)


def get_tree_graph(tree, parser, format=TreeGraphListener):
    """
    Returns a graph with :epkg:`networkx`.

    @param      tree        from @see fn parse_code
    @param      parser      the parser used to build the tree, output of @see fn parse_code
    @param      format      None or a class `ParseTreeListener <https://github.com/antlr/antlr4-python3/blob/master/src/antlr4/tree/Tree.py>`_
    @return                 string
    """
    if format is None:
        raise TypeError("format cannot be None")  # pragma: no cover
    walker = ParseTreeWalker()
    listen = format(parser)
    walker.walk(listen, tree)
    return listen
