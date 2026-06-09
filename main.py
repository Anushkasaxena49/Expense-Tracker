import os

FILE_NAME = "expenses.txt"

def add_expense():
    amount = input("Enter amount: ₹")
    category = input("Enter category: ")

    with open(FILE_NAME, "a") as file:
        file.write(f"{category},{amount}\n")

    print(" Expense Added Successfully!")

def view_expenses():
    if not os.path.exists(FILE_NAME):
        print("No expenses found!")
        return

    print("\n--- Expense List ---")

    with open(FILE_NAME, "r") as file:
        for line in file:
            category, amount = line.strip().split(",")
            print(f"{category} - ₹{amount}")

def total_expense():
    total = 0

    if not os.path.exists(FILE_NAME):
        print("Total Expense: ₹0")
        return

    with open(FILE_NAME, "r") as file:
        for line in file:
            category, amount = line.strip().split(",")
            total += float(amount)

    print(f"\n Total Expense: ₹{total}")

while True:
    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expense()

    elif choice == "4":
        print(" Goodbye!")
        break

    else:
        print(" Invalid Choice!")