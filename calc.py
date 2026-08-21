def calculadora(a, b, operacao):
    if operacao == "soma":
        return a + b
    elif operacao == "subtracao":
        return a - b
    elif operacao == "multiplicacao":
        return a * b
    elif operacao == "divisao":
        if b == 0:
            return "Erro: Divisão por zero não é permitida."
        return a / b
    else:
        return "Erro: Operação inválida."


def main():
    print("Calculadora simples")
    try:
        a = float(input("Digite o primeiro número: "))
        b = float(input("Digite o segundo número: "))
    except ValueError:
        print("Erro: Por favor, digite números válidos.")
        return

    op = input(
        "Digite a operação (soma, subtracao, multiplicacao, divisao): "
    ).strip().lower()

    resultado = calculadora(a, b, op)
    
    print(f"Resultado: {resultado}")


if __name__ == "__main__":
    main()
