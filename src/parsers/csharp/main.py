import sys

from antlr4 import CommonTokenStream, FileStream, InputStream

from CSharpLexer import CSharpLexer
from CSharpParser import CSharpParser


def main(argv):
    if len(sys.argv) > 1:
        stream = FileStream(sys.argv[1])
    else:
        stream = InputStream(sys.stdin.readline())

    lexer = CSharpLexer(stream)
    tokens = CommonTokenStream(lexer)
    parser = CSharpParser(tokens)
    tree = parser.prog()
    print(tree.toStringTree(recog=parser))


if __name__ == "__main__":
    main(sys.argv)
