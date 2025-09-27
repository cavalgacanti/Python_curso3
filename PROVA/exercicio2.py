def menu():
    print("escolha uma das opcoes:  ")
    print("1 - Soma")
    print("2 - Subtracao")
    print("3 - Multiplicacao")
    print("4 - Divisao")
    print("5 - Sair")
    
    
opcao = None

while opcao != "5": 
    menu()
    opcao = input("digite sua escolha: ")

    if opcao == "5":
        print("saindo da calculadora.")
        break

    if opcao in ["1", "2", "3", "4"]:
        num1 = float(input("digite o primeiro numero: "))
        num2 = float(input("digite o segundo numero: "))