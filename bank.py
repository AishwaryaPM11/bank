

def main():
    try:
        initial_balance = float(input("Enter initial balance: $"))
        deposit = float(input("Enter deposit amount: $"))

        updated_balance = initial_balance + deposit
        print(f"Updated balance after deposit: ${updated_balance:.2f}")
    except ValueError:
        print("Please enter valid numeric values.")

if __name__ == "__main__":
    main()
# bank_account.py

def main():
    try:
        # Get initial balance and deposit
        initial_balance = float(input("Enter initial balance: $"))
        deposit = float(input("Enter deposit amount: $"))

        # Update balance after deposit
        balance = initial_balance + deposit
        print(f"Balance after deposit: ${balance:.2f}")

        # Get withdrawal amount
        withdraw = float(input("Enter withdrawal amount: $"))

        # Check for sufficient funds
        if withdraw > balance:
            print("Insufficient funds for this withdrawal.")
        else:
            balance -= withdraw
            print(f"Balance after withdrawal: ${balance:.2f}")

    except ValueError:
        print("Invalid input. Please enter numeric values.")

if __name__ == "__main__":
    main()

