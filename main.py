from lexer import Lexer
from parser import Parser

def main():
    text = input("Enter a decimal number:\n")

    lexer = Lexer(text + '\n')
    tokens = lexer.tokenize()

    parser = Parser(tokens)

    try:
        result = parser.parse()
        print("Number of binary digits =", result)
    except:
        print("Invalid Input!")

if __name__ == "__main__":
    main()