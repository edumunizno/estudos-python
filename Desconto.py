idade = int(input("Digite sua idade: "))
cartão = input("Você possui cartão da loja? sim/não: "
               ).strip().lower()

if idade >=60 or cartão == "sim":
    print("Você tem direito ao desconto")

else:
    print("Você não tem direito ao desconto")
