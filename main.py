print ("-- Saque Eletrônico --")

from acesso import Verificar_acesso


nome_cliente = "Estevão Rodrigues"
tipo_de_conta = "Conta corrente"
saldo_conta = 2300.00

def opcaos():
    global saldo_conta
    while True:
        print ("1 Consultar Saldo")
        print ("2 Depositar dinheiro")
        print ("3 Sacar dinheiro")
        print ("4 Consultar extrato")
        print ("5 Sair")

    
        choice = input ("\nEscolha uma opção:")

        if choice == "1":
            print(f"\nSeu saldo atual é: R$ {saldo_conta:.2f}")


        elif choice == "2":
            deposito = float(input("Informe o valor do depósito: "))
            if deposito <= 0:
                print("Valor de depósito inválido!.")
            else:
                saldo_conta += deposito
                print(f"Depósito no valor de R$ {deposito:.2f} realizado como sucesso!")


        elif choice == "3":
            saque = float(input("Informe o valor do saque:"))

            if saque <= 0:
                print("Valor de saque inválido!.")
            elif saque > saldo_conta:
                print("Saldo insuficiente para o saque")
            else:
                saldo_conta -= saque
                print(f"Saque no valor de {saque:.2f} realizado com sucesso!")

        
        elif choice == "4":
            print(f"\nExtrato da conta de: {nome_cliente}")
            print(f"\nTipo de conta: {tipo_de_conta}")
            print(f"\nSaldo atual: R$ {saldo_conta:.2f}")

        elif choice == "5":
            print("Saindo do sistema...")
            break   

        else: 
            print("Opção inválida. Por favor, escolha uma opção válida.")
        
        
        input ("\nPressione Enter para voltar para o Menu Principal...")

if Verificar_acesso():
    opcaos()

    
        