print("-- Electronic Withdrawal System --")

from user import verify_access


customer_name = "Estevão Rodrigues"
account_type = "Checking Account"
account_balance = 2300.00


def options():
    global account_balance

    while True:
        print("1 Check Balance")
        print("2 Deposit Money")
        print("3 Withdraw Money")
        print("4 Check Statement")
        print("5 Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            print(f"\nYour current balance is: R$ {account_balance:.2f}")

        elif choice == "2":
            deposit = float(input("Enter the deposit amount: "))

            if deposit <= 0:
                print("Invalid deposit amount!")
            else:
                account_balance += deposit
                print(f"Deposit of R$ {deposit:.2f} completed successfully!")

        elif choice == "3":
            withdrawal = float(input("Enter the withdrawal amount: "))

            if withdrawal <= 0:
                print("Invalid withdrawal amount!")
            elif withdrawal > account_balance:
                print("Insufficient balance for withdrawal!")
            else:
                account_balance -= withdrawal
                print(f"Withdrawal of R$ {withdrawal:.2f} completed successfully!")

        elif choice == "4":
            print(f"\nAccount statement for: {customer_name}")
            print(f"\nAccount type: {account_type}")
            print(f"\nCurrent balance: R$ {account_balance:.2f}")

        elif choice == "5":
            print("Exiting the system...")
            break

        else:
            print("Invalid option. Please choose a valid option.")

        input("\nPress Enter to return to the main menu...")


if verify_access():
    options()


    
        