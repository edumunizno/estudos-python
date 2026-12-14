primeiro_numero = float(input("Digite o primeiro número: "))
operacao = input("Digite a operacao: +, -, *, /: ")
segundo_numero = float(input("Digite o segundo número: "))

if operacao =="+":
    resultado = primeiro_numero + segundo_numero
    print(f"Resultado: {resultado} ")

elif operacao =="-":
    resultado = primeiro_numero - segundo_numero
    print(f"Resultado: {resultado} ")

elif operacao =="**":
    resultado = primeiro_numero ** segundo_numero       
    print(f"Resultado: {resultado} ")        

elif operacao =="/":
    if segundo_numero == 0:
       print("Não é possível dividir por zero. ")
    else:
        resultado = primeiro_numero / segundo_numero
        print(f"Resultado: {resultado} ")    

else:
    print("Operação inválida. ")

