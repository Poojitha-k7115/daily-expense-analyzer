import json

FILE_NAME = "expenses.json"

def load_expenses():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except:
        return []

def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)

def add_expense(expenses):
    amount = float(input("Enter amount spent: "))
    category = input("Enter category (Food/Travel/Study/etc): ")
    description = input("Enter short description: ")

    expense = {
        "amount": amount,
        "category": category,
        "description": description
    }

    expenses.append(expense)
    save_expenses(expenses)
    print("Expense added successfully!")

def show_summary(expenses):
    total = 0
    category_summary = {}

    for exp in expenses:
        total += exp["amount"]
        cat = exp["category"]
        category_summary[cat] = category_summary.get(cat, 0) + exp["amount"]

    print("\nTotal Expense:", total)
    print("\nCategory-wise Expense:")
    for cat, amt in category_summary.items():
        print(cat, ":", amt)

def main():
    expenses = load_expenses()

    while True:
        print("\n--- Daily Expense Analyzer ---")
        print("1. Add Expense")
        print("2. View Summary")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_summary(expenses)
        elif choice == "3":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")

main()
