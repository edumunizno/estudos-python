quantidade = int(input("Quantos números deseja informar? "))

numeros = []

for contador in range(1, quantidade + 1):
    numero = float(input(f"Digite o {contador}° número: "))
    numeros.append(numero)

    soma = sum(numeros)
    media = soma / quantidade
    maior = max(numeros)
    menor = min(numeros)

    print(f"soma: {soma}")
    print(f"media: {media:.2f}")
    print(f"maior: {maior}")
    print(f"menor: {menor}")
