from time import time

from antlr_grammar_use import get_csharp_parser_listener, get_parser_lexer, parse_code

code = """
namespace hello
{
    public static class world
    {
        public static double function(double x, doubly y)
        {
            return x+y ;
        }
    }
}
"""
with open("AllInOneNoPreprocessor.cs") as file:
    code = file.read()
clparser, cllexer = get_parser_lexer("C#")
parser = parse_code(code, clparser, cllexer)
start = time()
tree = parser.compilation_unit()
end = time()
print(f"Time: {end-start}")
tree_str = get_csharp_parser_listener(tree, parser)
print(tree_str)
