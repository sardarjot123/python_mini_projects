import os
from datetime import date

FILE_NAME = "expenses.txt"

def add_expense():
    try:
        category = input("Enter category: ").strip()
        if not category:
            raise ValueError("Category cannot be empty")

        amount = float(input("Enter amount: "))
        if amount <= 0:
            raise ValueError("Amount must be positive")

        today = date.today().strftime("%Y-%m-%d")

        with open(FILE_NAME, "a") as f:
            f.write(f"{today},{category},{amount}\n")

        print("Expense added successfully!\n")

    except ValueError as e:
        print(f"Invalid input: {e}\n")


def read_expenses():
    if not os.path.exists(FILE_NAME):
        print("No expenses recorded yet.\n")
        return []

    expenses = []
    with open(FILE_NAME, "r") as f:
        for line in f:
            parts = line.strip().split(",")
            if len(parts) == 3:
                date_str, category, amount = parts
                try:
                    expenses.append((date_str, category, float(amount)))
                except ValueError:
                    continue
    return expenses


def summarize_by_category():
    expenses = read_expenses()
    if not expenses:
        return

    summary = {}
    for _, category, amount in expenses:
        summary[category] = summary.get(category, 0) + amount

    print("\nExpense Summary by Category:")
    print("-----------------------------")
    for category, total in summary.items():
        print(f"{category}: {total:.2f}")
    print()


def show_all_expenses():
    expenses = read_expenses()
    if not expenses:
        return

    print("\nAll Expenses:")
    print("-------------")
    for date_str, category, amount in expenses:
        print(f"{date_str} | {category} | {amount:.2f}")
    print()


def main():
    while True:
        print("1. Add Expense")
        print("2. Show All Expenses")
        print("3. Summarize by Category")
        print("4. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            show_all_expenses()
        elif choice == "3":
            summarize_by_category()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.\n")


if __name__ == "__main__":
    main()