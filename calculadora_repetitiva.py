while True:
    primeiro_numero = float(input("Digite o primeiro número: "))
    operacao = input("Digite a operação (+, -, * ou /): ").strip()
    segundo_numero = float(input("Digite o segundo número: "))

    if operacao == "+":
        resultado = primeiro_numero + segundo_numero
        print(f"Resultado: {resultado}")

    elif operacao == "-":
        resultado = primeiro_numero - segundo_numero
        print(f"Resultado: {resultado}")

    elif operacao == "*":
        resultado = primeiro_numero * segundo_numero
        print(f"Resultado: {resultado}")

    elif operacao == "/":
        if segundo_numero == 0:
            print("Erro: não é possível dividir por zero.")
        else:
            resultado = primeiro_numero / segundo_numero
            print(f"Resultado: {resultado}")

    else:
        print("Operação inválida.")

    continuar = input(
        "Deseja fazer outra operação? sim/s ou não/n : "
        ).strip().lower()

    if continuar not in ["sim", "s"]:
        print("Calculadora encerrada.")
        break