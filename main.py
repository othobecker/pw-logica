idade = int(input("Qual a sua idade: "))
altura = float(input("Qual a sua altura: "))

if idade < 4:
    print("Entrada gratuita! Precisa de acompanhante!")
elif idade <= 12 and altura >= 1.20:
    print("Meia-entrada infantil. Pode ir em todos os brinquedos!")
elif idade <= 12 and altura < 1.20:
    print("Meia-entrada infantil. Apenas bninquedos para crianças!")
elif idade >= 13 and idade <= 64:
    print("Entrada!")
else:
    print("Entrada gratuita para idosos (65+)!")