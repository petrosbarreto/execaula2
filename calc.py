def calculadora(a, b, operacao):
    if operacao == "soma":
        return a + b

    elif operacao == "subtracao":
        return a - b

    elif operacao == "multiplicacao":
        return a * b

    elif operacao == "divisao":
        if b == 0:
            return "Erro: não é possível dividir por zero."
        return a / b

    else:
        return "Erro: operação inválida."


def main():
    print("=== Calculadora Simples ===")

    a = float(input("Digite o primeiro número: "))
    b = float(input("Digite o segundo número: "))

    op = input(
        "Digite a operação "
        "(soma, subtracao, multiplicacao, divisao): "
    ).lower()

    resultado = calculadora(a, b, op)

    print(f"Resultado: {resultado}")


if __name__ == "__main__":
    main()
