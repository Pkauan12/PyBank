def Verificar_acesso():
    global cpf
    cpf = "45012345678"
    global senha
    senha = "7514"

    while True:
        cpf_digitado = input("\nDigite seu cpf:")
        cpf_digitado = cpf_digitado.strip().replace(".","").replace("-","").replace(" ","")

        if cpf_digitado != cpf: 
            input("CPF Incorreto! Aperte enter para digitar novamente...")
            continue
        
        senha_digitada = input("Digite sua senha:")
        if senha_digitada != senha:
            input("Senha incorreta! Aperte enter para digitar novamente... ")
        else:
            print ("Bem-vindo!")
            return True

