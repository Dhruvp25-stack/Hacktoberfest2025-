# ATM Simulator Program in Python
# Features: Balance Check | Deposit | Withdraw | Exit

balance = 5000  # Initial balance

def check_balance():
    print(f"\n✅ Your current balance is: ₹{balance}\n")

def deposit():
    global balance
    amount = int(input("Enter amount to deposit: ₹"))
    if amount > 0:
        balance += amount
        print(f"✅ ₹{amount} deposited successfully!")
        check_balance()
    else:
        print("❌ Invalid amount!")

def withdraw():
    global balance
    amount = int(input("Enter amount to withdraw: ₹"))
    if amount > balance:
        print("❌ Insufficient balance!")
    elif amount <= 0:
        print("❌ Invalid amount!")
    else:
        balance -= amount
        print(f"✅ ₹{amount} withdrawn successfully!")
        check_balance()

def atm_menu():
    while True:
        print("""
------ ATM MENU ------
1. Check Balance
2. Deposit Money
3. Withdraw Money
4. Exit
----------------------
""")
        choice = input("Enter your choice: ")

        if choice == "1":
            check_balance()
        elif choice == "2":
            deposit()
        elif choice == "3":
            withdraw()
        elif choice == "4":
            print("✅ Thank you for using ATM. Goodbye!")
            break
        else:
            print("❌ Invalid choice, try again!")

# Start program
atm_menu()
