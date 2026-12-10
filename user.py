def verify_access():
    global cpf
    cpf = "45012345678"
    global password
    password = "7514"

    while True:
        entered_cpf = input("\nEnter your CPF: ")
        entered_cpf = entered_cpf.strip().replace(".", "").replace("-", "").replace(" ", "")

        if entered_cpf != cpf:
            input("Incorrect CPF! Press Enter to try again...")
            continue

        entered_password = input("Enter your password: ")

        if entered_password != password:
            input("Incorrect password! Press Enter to try again...")
        else:
            print("Welcome!")
            return True

