def calculadora(a, b, operacao):
    if operacao == "soma":
        return a + b
    elif operacao == "subtracao":
        return a - b
    elif operacao == "multiplicacao":
        return a * b
    elif operacao == "divisao":
        if (a <= 0) or (b <= 0):
            print("Erro: divisão por zero. Tente novamente.")
            return
        else:
            return a / b  # erro corrigido: não trata divisão por zero
    else:
        return None


def main():
    print("Calculadora simples")
    a = int(input("Digite o primeiro numero: "))
    b = int(input("Digite o segundo numero: "))
    op = input("Digite a operacao (soma, subtracao, multiplicacao, divisao): ")

    resultado = calculadora(a, b, op)
    print(f"Resultado:  {resultado}")  # erro corrigido: concatenando string com número


if __name__ == "__main__":
    main()
