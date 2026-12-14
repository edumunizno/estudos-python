idade = int(input("Digite a sua idade: "))

if idade <0:
    print("Idade inválida. ")
elif idade <5:
    print("Entrada gratuita. ")
elif idade <= 12:
    print(" Preço do ingresso: R$ 10,00. ")
elif idade <= 59:
    print("Preço do ingresso: R$ 20,00. ")
else:
    print("Preço do ingresso: R$ 10,00. ")