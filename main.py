# numero = float(input("Digite um número aleatório: "))

# dobro = numero * 2
# triplo = numero * 3
# metade = numero * 0.5

# print(f"O seu número é {numero}, logo, seu dobro é {dobro}, seu triplo é {triplo} e a sua metade é {metade}!")


def dobro(numero):
    return numero * 2
    
def triplo(numero):
  return numero * 3

def metade(numero):
    return numero * 0.5

numero = float(input("Digite um valor: "))


dois = dobro(numero)
tres = triplo(numero)
meio = metade(numero)

print(f"Dobro: {dois}")
print(f"Triplo: {tres}")
print(f"Metade: {meio}")