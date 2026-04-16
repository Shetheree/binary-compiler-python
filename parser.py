from lexer import TT_NUM, TT_NL, TT_EOF

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def current(self):
        return self.tokens[self.pos]

    def advance(self):
        self.pos += 1

    def parse(self):
        tok = self.current()

        if tok.type == TT_NUM:
            num = tok.value
            self.advance()

            if self.current().type == TT_NL:
                return self.binary_count(num)
            else:
                raise Exception("Expected newline")

        else:
            raise Exception("Invalid Input")

    def binary_count(self, n):
        count = 1
        while n > 1:
            n = n // 2
            count += 1
        return count