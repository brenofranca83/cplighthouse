from antlr4 import *


class CSharpLexerBase(Lexer):
    INTERPOLATION_FORMAT: int = None  # must be defined on CSharpLexer subclass

    def __init__(self, input, output):
        Lexer.__init__(self, input, output)
        self._input = input
        self.interpolatedStringLevel = 0
        self.interpolatedVerbatiums = []
        self.curlyLevels = []
        self.verbatium = False

    def OnInterpolatedRegularStringStart(self):
        self.interpolatedStringLevel += 1
        self.interpolatedVerbatiums.append(False)
        self.verbatium = False

    def OnInterpolatedVerbatiumStringStart(self):
        self.interpolatedStringLevel += 1
        self.interpolatedVerbatiums.append(True)
        self.verbatium = True

    def OnOpenBrace(self):
        if self.interpolatedStringLevel > 0:
            self.curlyLevels.append(self.curlyLevels.pop() + 1)

    def OnCloseBrace(self):
        if self.interpolatedStringLevel > 0:
            self.curlyLevels.append(self.curlyLevels.pop() - 1)
            if self.curlyLevels[-1] == 0:
                self.curlyLevels.pop()
                self.skip()
                self.popMode()

    def OnColon(self):
        if self.interpolatedStringLevel > 0:
            ind = 1
            switchToFormatString = True
            while self._input.LA(ind) != ord("}"):
                if self._input.LA(ind) == ord(":") or self._input.LA(ind) == ord(")"):
                    switchToFormatString = False
                    break
                ind += 1
            if switchToFormatString:
                self.mode(self.INTERPOLATION_FORMAT)

    def OpenBraceInside(self):
        self.curlyLevels.append(1)

    def OnDoubleQuoteInside(self):
        self.interpolatedStringLevel -= 1
        self.interpolatedVerbatiums.pop()
        self.verbatium = (
            self.interpolatedVerbatiums[-1]
            if len(self.interpolatedVerbatiums) > 0
            else False
        )

    def OnCloseBraceInside(self):
        self.curlyLevels.pop()

    def IsRegularCharInside(self):
        return not self.verbatium

    def IsVerbatiumDoubleQuoteInside(self):
        return self.verbatium
