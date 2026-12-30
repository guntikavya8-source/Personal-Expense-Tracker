
import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"

FIELDS = ["id", "date", "category", "description", "amount"]


def initialize_file():
    """Create the expense file if it does not exist."""
    if not os.path.exists(FILE_NAME) or os.path.getsize(FILE_NAME) == 0:
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()


def read_expenses():
    """Read all expenses from CSV."""
    initialize_file()

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)


def add_expense():
    expenses = read_expenses()

    print("\n--- Add New Expense ---")

    date = input("Enter date (YYYY-MM-DD): ").strip()

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format!")
        return

    category = input("Enter category: ").strip().title()
    description = input("Enter description: ").strip()

    if not category or not description:
        print("Category and description cannot be empty.")
        return

    try:
        amount = float(input("Enter amount (₹): "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return

    new_id = max([int(e["id"]) for e in expenses], default=0) + 1

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writerow({
            "id": new_id,
            "date": date,
            "category": category,
            "description": description,
            "amount": f"{amount:.2f}"
        })

    print("Expense added successfully!")


def view_expenses():
    expenses = read_expenses()

    print("\n--- All Expenses ---")

    if not expenses:
        print("No expenses recorded yet.")
        return

    print("-" * 75)
    print(f"{'ID':<5}{'Date':<15}{'Category':<18}"
          f"{'Description':<22}{'Amount (₹)':>12}")
    print("-" * 75)

    for expense in expenses:
        print(
            f"{expense['id']:<5}"
            f"{expense['date']:<15}"
            f"{expense['category']:<18}"
            f"{expense['description'][:20]:<22}"
            f"{float(expense['amount']):>12.2f}"
        )

    print("-" * 75)


def search_expenses():
    expenses = read_expenses()

    category = input(
        "\nEnter category to search: "
    ).strip().lower()

    results = [
        e for e in expenses
        if e["category"].lower() == category
    ]

    if not results:
        print("No expenses found in this category.")
        return

    print("\n--- Search Results ---")

    for expense in results:
        print(
            f"ID: {expense['id']} | "
            f"Date: {expense['date']} | "
            f"Category: {expense['category']} | "
            f"Description: {expense['description']} | "
            f"Amount: ₹{float(expense['amount']):.2f}"
        )


def monthly_summary():
    expenses = read_expenses()

    month = input(
        "\nEnter month (YYYY-MM): "
    ).strip()

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month format!")
        return

    monthly_expenses = [
        e for e in expenses
        if e["date"].startswith(month)
    ]

    if not monthly_expenses:
        print("No expenses found for this month.")
        return

    total = sum(
        float(e["amount"]) for e in monthly_expenses
    )

    print(f"\n--- Expense Summary for {month} ---")
    print(f"Number of expenses: {len(monthly_expenses)}")
    print(f"Total spending: ₹{total:.2f}")

    categories = {}

    for expense in monthly_expenses:
        category = expense["category"]
        categories[category] = (
            categories.get(category, 0)
            + float(expense["amount"])
        )

    print("\nCategory-wise spending:")

    for category, amount in categories.items():
        print(f"{category}: ₹{amount:.2f}")


def delete_expense():
    expenses = read_expenses()

    if not expenses:
        print("No expenses available to delete.")
        return

    try:
        expense_id = int(
            input("\nEnter expense ID to delete: ")
        )
    except ValueError:
        print("Enter a valid ID.")
        return

    updated_expenses = [
        e for e in expenses
        if int(e["id"]) != expense_id
    ]

    if len(updated_expenses) == len(expenses):
        print("Expense ID not found.")
        return

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(updated_expenses)

    print("Expense deleted successfully!")


def main():
    initialize_file()

    while True:
        print("\n================================")
        print("      PERSONAL EXPENSE TRACKER")
        print("================================")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Search by Category")
        print("4. Monthly Summary")
        print("5. Delete Expense")
        print("6. Exit")
        print("================================")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            search_expenses()
        elif choice == "4":
            monthly_summary()
        elif choice == "5":
            delete_expense()
        elif choice == "6":
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Invalid choice. Please enter 1-6.")


if __name__ == "__main__":
    main()
