# Initial wallet balance
wallet_balance = 50000


def add_money(balance):
    amount = float(input("Enter amount to add: "))
    balance += amount
    print(f"Money added successfully.")
    print(f"Updated Balance: ₹{balance}")
    return balance


def spend_money(balance):
    amount = float(input("Enter amount to spend: "))
    if amount > balance:
        print("Insufficient balance!")
    else:
        balance -= amount
        print("Money spent successfully.")
    print(f"Updated Balance: ₹{balance}")
    return balance


def check_balance(balance):
    print(f"Current Wallet Balance: {balance}")
    return balance


while True:
    print("\n--- E-Wallet Menu ---")
    print("Add money")
    print("Spend money")
    print("Check balance")
    print("Exit")

    choice = input("Choose an option: ").lower()

    if choice == "add money":
        wallet_balance = add_money(wallet_balance)

    elif choice == "spend money":
        wallet_balance = spend_money(wallet_balance)

    elif choice == "check balance":
        wallet_balance = check_balance(wallet_balance)

    elif choice == "exit":
        print("Thank you for using the E-Wallet!")
        break

    else:
        print("Invalid option! Please try again.")
