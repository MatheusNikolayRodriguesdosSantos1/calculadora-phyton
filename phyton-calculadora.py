# Calculadora Básica em Python
# Autor: Matheus Nikolay

def calculadora():
    print("=== CALCULADORA BÁSICA ===")

    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))

    print("\nEscolha a operação:")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")

    opcao = input("Opção: ")

    if opcao == "1":
        resultado = num1 + num2
    elif opcao == "2":
        resultado = num1 - num2
    elif opcao == "3":
        resultado = num1 * num2
    elif opcao == "4":
        if num2 != 0:
            resultado = num1 / num2
        else:
            print("Erro: divisão por zero!")
            return
    else:
        print("Opção inválida!")
        return

    print(f"\nResultado: {resultado}")

def dados_aluno():
    print("\n=== DADOS DO ALUNO ===")
    nome = input("Digite seu nome: ")
    idade = int(input("Digite sua idade: "))
    altura = float(input("Digite sua altura: "))

    print(f"\nNome: {nome}")
    print(f"Idade: {idade}")
    print(f"Altura: {altura:.2f}")

# Programa principal
while True:
    print("\n===== MENU =====")
    print("1 - Calculadora")
    print("2 - Dados do aluno")
    print("0 - Sair")

    escolha = input("Escolha: ")

    if escolha == "1":
        calculadora()
    elif escolha == "2":
        dados_aluno()
    elif escolha == "0":
        print("Encerrando...")
        break
    else:
        print("Opção inválida!")
