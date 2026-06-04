import json
import os

DATA_FILE = "../data/expenses.json"

def load_expenses():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

def save_expenses(expenses):
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=4)

def add_expense(expenses):
    category = input("Enter category (e.g. Food, Transport): ")
    description = input("Enter description: ")
    amount = float(input("Enter amount (₹): "))
    expense = {
        "id": len(expenses) + 1,
        "category": category,
        "description": description,
        "amount": amount
    }
    expenses.append(expense)
    save_expenses(expenses)
    print(f"✅ Expense added! ID: {expense['id']}")

def view_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return
    print("\n--- All Expenses ---")
    print(f"{'ID':<5} {'Category':<15} {'Description':<20} {'Amount':>10}")
    print("-" * 55)
    for e in expenses:
        print(f"{e['id']:<5} {e['category']:<15} {e['description']:<20} ₹{e['amount']:>9.2f}")
    print("-" * 55)

def delete_expense(expenses):
    view_expenses(expenses)
    try:
        eid = int(input("Enter ID to delete: "))
        original = len(expenses)
        expenses[:] = [e for e in expenses if e["id"] != eid]
        if len(expenses) < original:
            save_expenses(expenses)
            print("🗑️ Expense deleted!")
        else:
            print("ID not found.")
    except ValueError:
        print("Invalid input.")

def total_spending(expenses):
    total = sum(e["amount"] for e in expenses)
    print(f"\n💰 Total Spending: ₹{total:.2f}")

def main():
    expenses = load_expenses()
    while True:
        print("\n===== Expense Tracker =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Delete Expense")
        print("4. Total Spending")
        print("5. Exit")
        choice = input("Enter choice (1-5): ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            delete_expense(expenses)
        elif choice == "4":
            total_spending(expenses)
        elif choice == "5":
            print("Goodbye! 👋")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
