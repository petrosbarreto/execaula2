def calculadora(a, b, operacao):
    if operacao == "soma":
        return a + b
    elif operacao == "subtracao":
        return a - b
    elif operacao == "multiplicacao":
        return a * b
    elif operacao == "divisao":
        if b == 0:
            return "Erro: Divisão por zero não permitida" # correção do erro
        return a / b    
    else:
        return None


def main():
    print("Calculadora simples")
    a = int(input("Digite o primeiro numero: "))
    b = int(input("Digite o segundo numero: "))
    op = input("Digite a operacao (soma, subtracao, multiplicacao, divisao): ")

    resultado = calculadora(a, b, op)
    print("Resultado: " + resultado)  # erro: concatenando string com número


if __name__ == "__main__":
    main()
