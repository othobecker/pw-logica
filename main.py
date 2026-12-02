# # numero = float(input("Digite um número aleatório: "))

# # dobro = numero * 2
# # triplo = numero * 3
# # metade = numero * 0.5

# # print(f"O seu número é {numero}, logo, seu dobro é {dobro}, seu triplo é {triplo} e a sua metade é {metade}!")


# # def dobro(numero):
# #     return numero * 2
    
# # def triplo(numero):
# #   return numero * 3

# # def metade(numero):
# #     return numero * 0.5

# # numero = float(input("Digite um valor: "))


# # dois = dobro(numero)
# # tres = triplo(numero)
# # meio = metade(numero)

# # print(f"Dobro: {dois}")
# # print(f"Triplo: {tres}")
# # print(f"Metade: {meio}")


# # nomedoproduto = input("Escolha um produto: ")
# # preco = float(input("Preço do produto: "))
# # quantia = int(input("Quanto produtos? "))
# # precofinal = preco * quantia

# # print(f"Você irá pagar {precofinal} em {quantia} unidades de {nomedoproduto}")

# # nomedoproduto3 = input("Escolha um produto: ")
# # preco3 = float(input("Preço do produto:"))
# # quantia3 = int(input("Quanto produtos? "))
# # precofinal3 = preco3 * quantia3

# # print(f"Você irá pagar {precofinal3} em {quantia3} unidades de {nomedoproduto3}")

# # nomedoproduto2 = input("Escolha um produto: ")
# # preco2 = float(input("Preço do produto:"))
# # quantia2 = int(input("Quanto produtos? "))
# # precofinal2 = preco2 * quantia2

# # print(f"Você irá pagar {precofinal2} em {quantia2} unidades de {nomedoproduto2}")



# salario = float(input("Digite seu salário: R$"))

# porcento = 0.15 * salario

# bonus = salario + porcento

# print(f"Seu salario será de: R${bonus:.2f}")


def bonus(salario):
    return salario * 0.15

salario = float(input("Digite seu salário: "))


salariofinal = bonus(salario) + salario

print(f"Seu salário com o bonus é de {salariofinal}")