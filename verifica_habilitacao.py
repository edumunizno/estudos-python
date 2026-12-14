idade = int(input("Digite sua idade: "))
possui_carteira = input("Você possui carteira de motorista? sim/não: ").strip().lower()

if idade >=18 and possui_carteira == "sim":
    print("Você pode dirigir ")

else:
    print("Você não pode dirigir ")