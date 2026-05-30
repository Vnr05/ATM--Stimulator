import sys

# Create PIN
pin = input("Create your 4-digit PIN: ")

if len(pin) != 4 or not pin.isdigit():
    print("PIN must be exactly 4 digits.")
    sys.exit()

# Initial Balance
try:
    balance = float(input("Enter your initial balance: "))
except ValueError:
    print("Invalid balance.")
    sys.exit()

# Login Attempts
for attempt in range(3):
    entered_pin = input("Enter your ATM PIN: ")

    if entered_pin == pin:
        print("Login Successful!")

        while True:
            heading="====ATM MENU====".center(80) 
            print(f"\033[1m {heading}\033[0m")
            print("1. Check Balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Exit")

            try:
                choice = int(input("Enter your choice: "))
            except ValueError:
                print("Please enter a number between 1 and 4.")
                continue

            if choice == 1:
                print(f"Current Balance: ₹{balance:.2f}")

            elif choice == 2:
                try:
                    deposit = float(input("Enter deposit amount: "))
                    if deposit <= 0:
                        print("Amount must be greater than zero.")
                    else:
                        balance += deposit
                        print("Deposit Successful!")
                        print(f"Current Balance: ₹{balance:.2f}")
                except ValueError:
                    print("Invalid amount.")

            elif choice == 3:
                try:
                    withdraw = float(input("Enter withdrawal amount: "))
                    if withdraw <= 0:
                        print("Amount must be greater than zero.")
                    elif withdraw > balance:
                        print("Insufficient Balance.")
                    else:
                        balance -= withdraw
                        print("Withdrawal Successful!")
                        print(f"Current Balance: ₹{balance:.2f}")
                except ValueError:
                    print("Invalid amount.")

            elif choice == 4:
                print("Thank you for using the ATM!")
                print("Please take your card.")
                sys.exit()

            else:
                print("Invalid choice. Select 1-4.")

    else:
        remaining = 2 - attempt
        if remaining > 0:
            print(f"Wrong PIN! Attempts left: {remaining}")
        else:
            print("Card Blocked! Please contact your bank.")
            sys.exit()
