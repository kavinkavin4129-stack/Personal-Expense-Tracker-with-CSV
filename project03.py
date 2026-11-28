import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"


# Create CSV file if it doesn't exist
def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount", "Description"])


# Add expense
def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format!")
        return

    category = input("Enter category: ")

    try:
        amount = float(input("Enter amount: "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Invalid amount!")
        return

    description = input("Enter description: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print("Expense added successfully!")


# View all expenses
def view_expenses():
    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)
        rows = list(reader)

    if len(rows) <= 1:
        print("No expenses found.")
        return

    print("\n--- All Expenses ---")

    for row in rows:
        print(" | ".join(row))


# Filter expenses by category
def filter_expenses():
    category = input("Enter category to filter: ").lower()

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)
        found = False

        print("\n--- Filtered Expenses ---")

        for row in reader:
            if row["Category"].lower() == category:
                print(row)
                found = True

        if not found:
            print("No expenses found in this category.")


# Category summary
def expense_summary():
    totals = {}

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            category = row["Category"]
            amount = float(row["Amount"])

            totals[category] = totals.get(category, 0) + amount

    if not totals:
        print("No expenses available.")
        return

    print("\n--- Category Summary ---")

    for category, total in totals.items():
        print(f"{category}: Rs. {total:.2f}")

    grand_total = sum(totals.values())
    print(f"\nTotal expenses: Rs. {grand_total:.2f}")


# Main menu
def main():
    create_file()

    while True:
        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Filter Expenses by Category")
        print("4. Category Summary")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            expense_summary()

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()