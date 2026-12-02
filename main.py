c = float(input("Digite uma temperatura em Celcius: "))

fahrenheit = (c * 1.8) + 32

print(input(f"{fahrenheit}°F"))

f = float(input("Digite uma temperatura em Fahrenheit: "))

Celcius =  (f - 32) /  1.8

print(input(f"{Celcius}°C"))

k = float(input("Digite uma temperatura em Celcius: "))

Kelvin = k + 273.15

if k == (-273.15):
    print(input("Zero absoluto"))

else:

    print(input(f"{Kelvin}°K"))

k2 = float(input("Digite uma temperatura em Fahrenheit: "))

kelvin2 = ((f - 32) / 1.8) + 273.15

print(input(f"{kelvin2}°K"))

c2 = float(input("Digite uma temperatura em Kelvin: "))

celcius2 = c2 - 273.15 
print(f"{celcius2}°C")

f2 = float(input("Digite uma temperatura em Kelvin: "))

fahrenheit2 = ((c * 1.8) + 32) - 273.15
print(f"{fahrenheit2}°F")