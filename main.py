from lexer import analisador_lexico

def main():
    try:
        with open("input.cpp", "r", encoding="utf-8") as entrada:
            codigo = entrada.read()

        tokens = analisador_lexico(codigo)

        with open("saida_tokens.txt", "w", encoding="utf-8") as saida:
            for tipo, codigo, valor in tokens:
                saida.write(f"< {tipo}, {codigo}, {valor} >\n")

    except FileNotFoundError:
        print("O Arquivo 'input.cpp' não foi encontrado")
    except Exception as e:
        print(f"Erro durante a análise: {e}")

if __name__ == "__main__":
    main()
