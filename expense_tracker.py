import csv
import os
from datetime import datetime

FILENAME = "expenses.csv"
expenses = []
monthly_budget = 0.0


def load_expenses():
    global expenses
    if not os.path.exists(FILENAME):
        return
    with open(FILENAME, newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                expenses.append({
                    'date': row['date'],
                    'category': row['category'],
                    'amount': float(row['amount']),
                    'description': row['description']
                })
            except (KeyError, ValueError):
                continue
    print(f"[Loaded {len(expenses)} expense(s) from {FILENAME}]")


def save_expenses():
    with open(FILENAME, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['date', 'category', 'amount', 'description'])
        writer.writeheader()
        writer.writerows(expenses)
    print(f"[Expenses saved to {FILENAME}]")


def add_expense():
    print("\n--- Add Expense ---")

    while True:
        date = input("Date (YYYY-MM-DD): ").strip()
        try:
            datetime.strptime(date, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date format. Use YYYY-MM-DD.")

    category = input("Category (e.g. Food, Travel, Shopping, Bills, Health, Other): ").strip()
    if not category:
        print("Category cannot be empty.")
        return

    while True:
        try:
            amount = float(input("Amount: ").strip())
            if amount <= 0:
                print("Amount must be greater than 0.")
                continue
            break
        except ValueError:
            print("Invalid amount. Enter a number.")

    description = input("Description: ").strip()
    if not description:
        print("Description cannot be empty.")
        return

    expense = {
        'date': date,
        'category': category,
        'amount': amount,
        'description': description
    }
    expenses.append(expense)
    print(f"Expense added: {expense}")


def view_expenses():
    print("\n--- All Expenses ---")
    if not expenses:
        print("No expenses recorded yet.")
        return

    skipped = 0
    shown = 0
    print(f"{'#':<4} {'Date':<12} {'Category':<15} {'Amount':>10}  Description")
    print("-" * 60)
    for i, e in enumerate(expenses, 1):
        if not all([e.get('date'), e.get('category'), e.get('amount'), e.get('description')]):
            print(f"[Entry {i} skipped — incomplete data]")
            skipped += 1
            continue
        print(f"{i:<4} {e['date']:<12} {e['category']:<15} {e['amount']:>10.2f}  {e['description']}")
        shown += 1

    print("-" * 60)
    print(f"Total entries: {shown} shown, {skipped} skipped.")


def set_budget():
    global monthly_budget
    print("\n--- Set Monthly Budget ---")
    while True:
        try:
            monthly_budget = float(input("Enter your monthly budget: ").strip())
            if monthly_budget <= 0:
                print("Budget must be greater than 0.")
                continue
            break
        except ValueError:
            print("Invalid input. Enter a number.")
    print(f"Monthly budget set to: {monthly_budget:.2f}")


def track_budget():
    print("\n--- Track Budget ---")
    if monthly_budget <= 0:
        print("No budget set. Please set a budget first (option 3).")
        return

    total = sum(e['amount'] for e in expenses if isinstance(e.get('amount'), (int, float)))
    remaining = monthly_budget - total

    print(f"Monthly Budget : {monthly_budget:.2f}")
    print(f"Total Spent    : {total:.2f}")

    if remaining < 0:
        print(f"Status         : You have exceeded your budget by {abs(remaining):.2f}!")
    else:
        print(f"Status         : You have {remaining:.2f} left for the month.")

    # Category breakdown
    cats = {}
    for e in expenses:
        cats[e.get('category', 'Other')] = cats.get(e.get('category', 'Other'), 0) + e.get('amount', 0)
    if cats:
        print("\nBreakdown by category:")
        for cat, amt in sorted(cats.items(), key=lambda x: -x[1]):
            print(f"  {cat:<15} {amt:.2f}")


def display_menu():
    print("\n=============================")
    print("   Personal Expense Tracker  ")
    print("=============================")
    print("1. Add expense")
    print("2. View expenses")
    print("3. Set monthly budget")
    print("4. Track budget")
    print("5. Save expenses")
    print("6. Exit")
    print("-----------------------------")


def main():
    load_expenses()
    while True:
        display_menu()
        choice = input("Choose an option (1-6): ").strip()

        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            set_budget()
        elif choice == '4':
            track_budget()
        elif choice == '5':
            save_expenses()
        elif choice == '6':
            save_expenses()
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()
