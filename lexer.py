# Simple lexer for binary digit program

TT_NUM = 'NUM'
TT_NL  = 'NL'
TT_EOF = 'EOF'


class Token:
    def __init__(self, type_, value):
        self.type = type_
        self.value = value

    def __repr__(self):
        return f"{self.type}:{self.value}"


class Lexer:
    def __init__(self, text):
        self.text = text
        self.pos = 0

    def current(self):
        if self.pos < len(self.text):
            return self.text[self.pos]
        return None

    def advance(self):
        self.pos += 1

    def tokenize(self):
        tokens = []

        while self.current() is not None:
            ch = self.current()

            if ch in ' \t':
                self.advance()

            elif ch.isdigit():
                num = self.read_number()
                tokens.append(Token(TT_NUM, num))

            elif ch == '\n':
                tokens.append(Token(TT_NL, '\n'))
                self.advance()

            else:
                raise Exception("Invalid character")

        tokens.append(Token(TT_EOF, None))
        return tokens

    def read_number(self):
        num = ''
        while self.current() and self.current().isdigit():
            num += self.current()
            self.advance()
        return int(num)