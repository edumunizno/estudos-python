limite = int(input("Digite o limite da contagem: "))

contador = 1
soma_pares = 0
soma_impares = 0

while contador <= limite:
    if contador % 2 != 0:
       print(contador)
       soma_impares += contador
    else:
       soma_pares += contador
        
    contador += 1 

print(f"A soma dos números pares é: {soma_pares}")
print(f"A soma dos números ímpares é: {soma_impares}")  

