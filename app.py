# Personal Finance App

transactions = []

def add_income():
    amount = float(input("Enter income amount: ₹"))
    transactions.append(("Income", amount))
    print("Income added successfully!")

def add_expense():
    amount = float(input("Enter expense amount: ₹"))
    transactions.append(("Expense", amount))
    print("Expense added successfully!")

def view_balance():
    balance = 0

    for t_type, amount in transactions:
        if t_type == "Income":
            balance += amount
        else:
            balance -= amount

    print(f"\nCurrent Balance: ₹{balance:.2f}")

def view_transactions():
    if not transactions:
        print("No transactions found.")
        return

    print("\nTransaction History")
    print("-" * 30)

    for i, (t_type, amount) in enumerate(transactions, start=1):
        print(f"{i}. {t_type}: ₹{amount:.2f}")

while True:
    print("\n===== Personal Finance App =====")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Balance")
    print("4. View Transactions")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_income()

    elif choice == "2":
        add_expense()

    elif choice == "3":
        view_balance()

    elif choice == "4":
        view_transactions()

    elif choice == "5":
        print("Thank you for using the Personal Finance App!")
        break

    else:
        print("Invalid choice! Please try again.")