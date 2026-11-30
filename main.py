num1 = float(input("Primeiro número: "))
operacao = input("Operação (+, -, *, /, ^, %): ")
num2 = float(input("Segundo número: "))

match operacao:
    case "+":
        print(f"Resultado: {num1 + num2}")
    case "-":
        print(f"Resultado: {num1 - num2}")
    case "*":
        print(f"Resultado: {num1 * num2}")
    case "/":
        print(f"Resultado: {num1 / num2}")
    case "^":
        print(f"Resultado: {num1 ^ num2}")
    case "%":
        print(f"Resultado: {num1 % num2}")
        if num2 != 0:
            print(f"Resultado: {num1 / num2}")
        else:
            print("Erro: Divisão por zero!")
    case _:
        print("Operção inválida!")
        