import logging
from pathlib import Path

from expense import Expense
from validator import (
    validate_amount,
    validate_date,
    validate_category,
    validate_description
)
from storage import initialize_storage, add_expense, load_expenses


BASE_DIR = Path(__file__).resolve().parent
LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / "app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def add_new_expense():
    try:
        print("\n--- Add New Expense ---")

        date = validate_date(input("Enter date (YYYY-MM-DD): "))
        category = validate_category(input("Enter category: "))
        amount = validate_amount(input("Enter amount: "))
        description = validate_description(
            input("Enter description: ")
        )

        expense = Expense(date, category, amount, description)

        add_expense(expense)

        logging.info("New expense added: %s", category)
        print("\nExpense added successfully!")

    except ValueError as error:
        logging.warning("Invalid input: %s", error)
        print("\nError:", error)

    except OSError as error:
        logging.error("Storage error: %s", error)
        print("\nUnable to save expense. Please check file permissions.")


def view_expenses():
    try:
        expenses = load_expenses()

        print("\n--- All Expenses ---")

        if not expenses:
            print("No expenses found.")
            return

        print("-" * 75)
        print(f"{'Date':<15}{'Category':<15}{'Amount':<15}{'Description'}")
        print("-" * 75)

        for item in expenses:
            print(
                f"{item['date']:<15}"
                f"{item['category']:<15}"
                f"{item['amount']:<15}"
                f"{item['description']}"
            )

    except (OSError, ValueError) as error:
        logging.error("Unable to read expenses: %s", error)
        print("Unable to read expense records:", error)


def show_total():
    try:
        expenses = load_expenses()
        total = sum(float(item["amount"]) for item in expenses)

        print(f"\nTotal Expenses: Rs. {total:.2f}")

    except (OSError, ValueError) as error:
        logging.error("Total calculation failed: %s", error)
        print("Unable to calculate total:", error)


def category_summary():
    try:
        expenses = load_expenses()
        summary = {}

        for item in expenses:
            category = item["category"]
            amount = float(item["amount"])

            summary[category] = summary.get(category, 0) + amount

        print("\n--- Category-wise Summary ---")

        if not summary:
            print("No expense records available.")
            return

        for category, amount in sorted(summary.items()):
            print(f"{category}: Rs. {amount:.2f}")

    except (OSError, ValueError) as error:
        logging.error("Category summary failed: %s", error)
        print("Unable to generate summary:", error)


def main():
    initialize_storage()

    logging.info("Expense Tracker application started")

    while True:
        print("\n========== PERSONAL EXPENSE TRACKER ==========")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Calculate Total Expenses")
        print("4. Category-wise Summary")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ").strip()

        if choice == "1":
            add_new_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            show_total()

        elif choice == "4":
            category_summary()

        elif choice == "5":
            logging.info("Expense Tracker application closed")
            print("\nThank you for using Personal Expense Tracker!")
            break

        else:
            print("\nInvalid choice. Please select between 1 and 5.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nApplication interrupted by user.")
    except Exception:
        logging.exception("Unexpected application error")
        print("\nAn unexpected error occurred. Check logs/app.log.")