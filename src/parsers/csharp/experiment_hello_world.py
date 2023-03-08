import sys

from antlr4 import CommonTokenStream, FileStream, InputStream
from csharp_antlr4_implementations.CSharpLexer import CSharpLexer
from csharp_antlr4_implementations.CSharpParser import CSharpParser


def main(argv):
    if len(sys.argv) > 1:
        stream = FileStream(sys.argv[1])
    else:
        stream = InputStream(sys.stdin.readline())

    lexer = CSharpLexer(stream)
    tokens = CommonTokenStream(lexer)
    parser = CSharpParser(tokens)
    tree = parser.compilation_unit()
    print(tree.toStringTree(recog=parser))


# run it like
# python experiment_hello_world.py test/hello.cs
if __name__ == "__main__":
    main(sys.argv)
