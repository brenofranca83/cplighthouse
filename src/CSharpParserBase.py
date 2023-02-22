from abc import abstractmethod

from antlr4 import *


class CSharpParserBase(Parser):
    def __init__(self, input, output):
        Parser.__init__(self, input, output)

    @abstractmethod
    def is_ctx_instanceof_Local_variable_declarationContext(self):
        """
        Return True if self._ctx is a local variable declaration context.
        """

    def IsLocalVariableDeclaration(self):
        # as Test.CSharpParser.Local_variable_declarationContext
        if not self.is_ctx_instanceof_Local_variable_declarationContext():
            return False
        local_var_decl = self._ctx
        if local_var_decl is None:
            return True
        local_variable_type = local_var_decl.local_variable_type()
        if local_variable_type is None:
            return True
        if local_variable_type.getText() == "var":
            return False
        return True
