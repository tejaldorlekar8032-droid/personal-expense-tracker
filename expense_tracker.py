
import csv
from datetime import datetime

FILE = "expenses.csv"

FIELDS = ["date", "category", "description", "amount"]


# Create CSV file
def create_file():
    try:
        with open(FILE, "r", encoding="utf-8"):
            pass
    except FileNotFoundError:
        with open(FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()


# Load expenses
def load_expenses():
    with open(FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


# Display data in table format
def display_table(expenses):

    if not expenses:
        print("\nNo expenses found!")
        return

    print("\n" + "=" * 78)
    print(f"{'DATE':<15}{'CATEGORY':<15}{'DESCRIPTION':<25}{'AMOUNT':>15}")
    print("=" * 78)

    for e in expenses:
        print(
            f"{e['date']:<15}"
            f"{e['category']:<15}"
            f"{e['description']:<25}"
            f"Rs. {float(e['amount']):>10.2f}"
        )

    print("=" * 78)


# Add expense
def add_expense():

    print("\n--- ADD EXPENSE ---")

    date = input("Enter date (YYYY-MM-DD): ").strip()

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date! Example: 2026-12-02")
        return

    category = input("Enter category: ").strip().title()

    if not category:
        print("Category cannot be empty!")
        return

    description = input("Enter description: ").strip()

    if not description:
        print("Description cannot be empty!")
        return

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

    except ValueError:
        print("Please enter a valid amount!")
        return

    expense = {
        "date": date,
        "category": category,
        "description": description,
        "amount": f"{amount:.2f}"
    }

    with open(FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writerow(expense)

    print("\nExpense added successfully!")


# View all expenses
def view_expenses():

    print("\n--- ALL EXPENSES ---")

    expenses = load_expenses()
    display_table(expenses)


# Filter expenses
def filter_expenses():

    print("\n--- FILTER EXPENSES ---")
    print("1. Filter by Category")
    print("2. Filter by Month")

    choice = input("Enter choice: ").strip()

    expenses = load_expenses()

    if choice == "1":

        category = input("Enter category: ").strip().lower()

        filtered = [
            e for e in expenses
            if e["category"].lower() == category
        ]

        display_table(filtered)

    elif choice == "2":

        month = input("Enter month (YYYY-MM): ").strip()

        try:
            datetime.strptime(month, "%Y-%m")
        except ValueError:
            print("Invalid month! Example: 2026-12")
            return

        filtered = [
            e for e in expenses
            if e["date"][:7] == month
        ]

        display_table(filtered)

    else:
        print("Invalid choice!")


# Expense summary
def expense_summary():

    print("\n--- EXPENSE SUMMARY ---")

    expenses = load_expenses()

    if not expenses:
        print("No expenses available!")
        return

    totals = {}
    grand_total = 0

    for e in expenses:

        category = e["category"]
        amount = float(e["amount"])

        if category not in totals:
            totals[category] = 0

        totals[category] += amount
        grand_total += amount

    print("\nCategory-wise Summary")

    print("-" * 40)
    print(f"{'CATEGORY':<20}{'TOTAL':>15}")
    print("-" * 40)

    for category, total in totals.items():
        print(f"{category:<20}Rs. {total:>10.2f}")

    print("-" * 40)
    print(f"{'GRAND TOTAL':<20}Rs. {grand_total:>10.2f}")

    biggest = max(expenses, key=lambda e: float(e["amount"]))

    print("\nBiggest Expense:")
    print(biggest["description"], "-", biggest["amount"])


# Main menu
def main():

    create_file()

    while True:

        print("\n================================")
        print("     PERSONAL EXPENSE TRACKER")
        print("================================")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Expense Summary")
        print("5. Exit")
        print("================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            expense_summary()

        elif choice == "5":
            print("\nThank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
