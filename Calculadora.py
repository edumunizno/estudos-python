primeiro_numero = float(input("Digite o primeiro número: "))
segundo_numero = float(input("Digite o segundo número: "))

soma = primeiro_numero + segundo_numero
subtração = primeiro_numero - segundo_numero
multiplicação = primeiro_numero * segundo_numero
divisão = primeiro_numero / segundo_numero

if segundo_numero != 0:
    divisão = primeiro_numero / segundo_numero
else:
    divisão = "Não é possível dividir por zero"

print()
print(f"---------Resultados---------")
print(f"Soma: {soma}")
print(f"Subtração: {subtração}")
print(f"Multiplicação: {multiplicação}")
print(f"Divisão: {divisão}")