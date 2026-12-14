numero = int(input("Digite um numero: "))
limite = int(input("Calcular até qual multiplicador? "))

for multiplicador in range(1, limite + 1):
    resultado = numero * multiplicador
    print(f"{numero} x {multiplicador} = {resultado}")      