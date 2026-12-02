num1 = float(input("Escolha um número: "))
num2 = float(input("Escolha outro número: "))

soma = num1 + num2
subtracao = num1 - num2 
vezes = num1 * num2
if num2 != 0:
    divisao = num1 / num2
else:
    print("Sua divisão é inválida!")

print(
    f"A soma dos números é: {soma}. A subtração é: {subtracao}. A divisão é: {divisao}. E por último a multiplicação é: {vezes}."
      )

