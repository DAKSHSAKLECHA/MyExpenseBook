import os
from datetime import datetime

FILE_NAME = "expenses.txt"

# ---------- ADD EXPENSE ----------
def add_expense():
    amount = input("Enter amount: ")
    category = input("Enter category (Food/Travel/Recharge/College/Other): ")
    note = input("Enter note: ")
    date = datetime.now().strftime("%Y-%m-%d")

    with open(FILE_NAME, "a") as file:
        file.write(f"{date},{amount},{category},{note}\n")
    print("Expense added successfully!\n")

# ---------- VIEW EXPENSES ----------
def view_expenses():
    if not os.path.exists(FILE_NAME):
        print("No expenses found.\n")
        return

    print("\n--- All Expenses ---")
    with open(FILE_NAME, "r") as file:
        for i, line in enumerate(file, start=1):
            date, amount, category, note = line.strip().split(",")
            print(f"{i}. {date} | ₹{amount} | {category} | {note}")
    print()

# ---------- UPDATE EXPENSE ----------
def update_expense():
    view_expenses()

    try:
        index = int(input("Enter expense number to update: ")) - 1
    except ValueError:
        print("Invalid input.\n")
        return

    with open(FILE_NAME, "r") as file:
        records = file.readlines()

    if index < 0 or index >= len(records):
        print("Invalid expense number.\n")
        return
    date, amount, category, note = records[index].strip().split(",")

    print("Press Enter to keep old value")
    new_amount = input(f"Amount ({amount}): ") or amount
    new_category = input(f"Category ({category}): ") or category
    new_note = input(f"Note ({note}): ") or note

    records[index] = f"{date},{new_amount},{new_category},{new_note}\n"

    with open(FILE_NAME, "w") as file:
        file.writelines(records)
    print("Expense updated successfully!\n")

# ---------- DELETE EXPENSE ----------
def delete_expense():
    view_expenses()

    try:
        index = int(input("Enter expense number to delete: ")) - 1
    except ValueError:
        print("Invalid input.\n")
        return

    with open(FILE_NAME, "r") as file:
        records = file.readlines()

    if index < 0 or index >= len(records):
        print("Invalid expense number.\n")
        return
    records.pop(index)

    with open(FILE_NAME, "w") as file:
        file.writelines(records)
    print("Expense deleted successfully!\n")

# ---------- TODAY EXPENSE ----------
def today_expense():
    today = datetime.now().strftime("%Y-%m-%d")
    total = 0

    if not os.path.exists(FILE_NAME):
        print("No expenses found.\n")
        return

    with open(FILE_NAME, "r") as file:
        for line in file:
            date, amount, _, _ = line.strip().split(",")
            if date == today:
                total += float(amount)
    print(f"\nToday's Expense: ₹{total}\n")

# ---------- MONTHLY EXPENSE ----------
def monthly_expense():
    month = input("Enter month (YYYY-MM): ")
    total = 0

    if not os.path.exists(FILE_NAME):
        print("No expenses found.\n")
        return

    with open(FILE_NAME, "r") as file:
        for line in file:
            date, amount, _, _ = line.strip().split(",")
            if date.startswith(month):
                total += float(amount)
    print(f"Total expense for {month}: ₹{total}\n")

# ---------- YEARLY EXPENSE ----------
def yearly_expense():
    year = input("Enter year (YYYY): ")
    total = 0

    if not os.path.exists(FILE_NAME):
        print("No expenses found.\n")
        return

    with open(FILE_NAME, "r") as file:
        for line in file:
            date, amount, _, _ = line.strip().split(",")
            if date.startswith(year):
                total += float(amount)
    print(f"Total expense for {year}: ₹{total}\n")

# ---------- MENU ----------
def menu():
    while True:
        print("Personal Expense Monitor")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Update Expense")
        print("4. Delete Expense")
        print("5. Today's Expense")
        print("6. Monthly Expense")
        print("7. Yearly Expense")
        print("8. Exit")

        choice = input("Enter choice (1-8): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            update_expense()
        elif choice == "4":
            delete_expense()
        elif choice == "5":
            today_expense()
        elif choice == "6":
            monthly_expense()
        elif choice == "7":
            yearly_expense()
        elif choice == "8":
            print("Exiting...")
            break
        else:
            print("Invalid choice\n")
menu()