import re
from tokens import PALAVRA_RESERVADA, IDENTIFICADOR, DELIMITADOR, OPERADOR, NUMERO, STRING

TOKEN_REGEX = [
    ("COMENTÁRIO", r'//.*?$|/\*.*?\*/'),
    ("STRING", r'"[^"\n]*"'),
    ("NÚMERO", r'\b\d+(\.\d+)?\b'),
    ("IDENTIFICADOR", r'\b[a-zA-Z_][a-zA-Z0-9_]*\b'),
    ("OPERADOR", '|'.join(map(re.escape, sorted(OPERADOR.keys(), key=len, reverse=True)))),
    ("DELIMITADOR", '|'.join(map(re.escape, DELIMITADOR.keys()))),
]

MASTER_REGEX = '|'.join(f'(?P<{name}>{pattern})' for name, pattern in TOKEN_REGEX)
compiled_regex = re.compile(MASTER_REGEX, re.MULTILINE | re.DOTALL)

def analisador_lexico(codigo):
    tokens = []

    for match in compiled_regex.finditer(codigo):
        tipo = match.lastgroup
        valor = match.group()

        if tipo == "COMENTÁRIO":
            continue

        elif tipo == "IDENTIFICADOR":
            if valor in PALAVRA_RESERVADA:
                tokens.append(("PALAVRA_RESERVADA", PALAVRA_RESERVADA[valor], valor))
            else:
                tokens.append(("IDENTIFICADOR", IDENTIFICADOR, valor))

        elif tipo == "NÚMERO":
            tokens.append(("NÚMERO", NUMERO, valor))

        elif tipo == "STRING":
            tokens.append(("STRING", STRING, valor))

        elif tipo == "OPERADOR":
            tokens.append(("OPERADOR", OPERADOR[valor], valor))

        elif tipo == "DELIMITADOR":
            tokens.append(("DELIMITADOR", DELIMITADOR[valor], valor))

    return tokens
