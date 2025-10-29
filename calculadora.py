def soma(a, b)
    return a + b

def subtrai(a, b)
    return a - b

def mutiplica(a, b)
    return a * b

def divide(a, b)
    if b == 0:
    return "Erro: divisão por zero"


print("=== Calculadora Python do Guilherme ===")
print("operações disponiveis para aplicação")
print("1 - Soma")
print("2 - Subtração")
print("1 - Multiplicação")
print("1 - Divisão")

opcao = input("Escolha uma das operações (1/2/3/4): ")

num1 = float(input("Digite o segundo número: "))
num2 = float(input("Digite o segundo número: "))

if opcao == "1":
    print(f"Resultado: [soma(num1, num2)]")
elif opcao == "2":
    print(f"Resultado: [subtrai(num1, num2)]")
elif opcao == "3":
    print(f"Rsultado: [multiplica(num1, num2)]")  
elif opcao =="4":
    print(f"Resultado: [divide(num1, num2)]")
print("Opção inválida")