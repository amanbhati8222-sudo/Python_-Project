import csv
import os
from datetime import date, datetime

# Personal Expense and Budget Analyzer
# Data is stored in CSV files in the data folder.

DATA_DIR = "data"
EXPENSE_FILE = os.path.join(DATA_DIR, "expenses.csv")
INCOME_FILE = os.path.join(DATA_DIR, "income.csv")
BUDGET_FILE = os.path.join(DATA_DIR, "budgets.csv")

CATEGORIES = [
    "Food", "Travel", "Shopping", "Education",
    "Entertainment", "Bills", "Health", "Other"
]

EXPENSE_FIELDS = ["id", "date", "description", "category", "amount"]
INCOME_FIELDS = ["id", "date", "source", "amount"]
BUDGET_FIELDS = ["month", "category", "limit"]


def initialize_files():
    """Create the data folder and CSV files with headers if needed."""
    os.makedirs(DATA_DIR, exist_ok=True)
    file_headers = [
        (EXPENSE_FILE, EXPENSE_FIELDS),
        (INCOME_FILE, INCOME_FIELDS),
        (BUDGET_FILE, BUDGET_FIELDS)
    ]

    for filename, headers in file_headers:
        if not os.path.exists(filename):
            with open(filename, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(headers)


def read_records(filename):
    """Read all records from a CSV file and return them as dictionaries."""
    with open(filename, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def write_records(filename, fields, records):
    """Replace a CSV file's records while preserving its header."""
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)


def generate_id():
    """Create a timestamp-based transaction ID."""
    return datetime.now().strftime("%Y%m%d%H%M%S%f")


def get_valid_amount():
    """Accept only a positive numeric amount."""
    while True:
        try:
            amount = float(input("Amount (Rs.): ").strip())
            if amount <= 0:
                print("Amount must be greater than zero.")
            else:
                return round(amount, 2)
        except ValueError:
            print("Invalid amount. Enter a number, for example 125.50.")


def get_valid_date():
    """Ask for a date in YYYY-MM-DD format; Enter means today's date."""
    while True:
        value = input("Date (YYYY-MM-DD, press Enter for today): ").strip()
        if value == "":
            return date.today().isoformat()
        try:
            return datetime.strptime(value, "%Y-%m-%d").date().isoformat()
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD, for example 2026-11-30.")


def get_valid_month():
    """Accept a month in YYYY-MM format."""
    while True:
        month = input("Month (YYYY-MM): ").strip()
        try:
            datetime.strptime(month, "%Y-%m")
            return month
        except ValueError:
            print("Invalid month. Use YYYY-MM, for example 2026-11.")


def choose_category():
    print("\nChoose a category:")
    for number, category in enumerate(CATEGORIES, start=1):
        print(f"{number}. {category}")

    while True:
        try:
            choice = int(input("Category number: ").strip())
            if 1 <= choice <= len(CATEGORIES):
                return CATEGORIES[choice - 1]
            print("Choose a number from the category list.")
        except ValueError:
            print("Enter a whole number.")


def add_expense():
    print("\n--- Add Expense ---")
    description = input("Description: ").strip()
    if not description:
        print("Description cannot be empty.")
        return

    category = choose_category()
    amount = get_valid_amount()
    transaction_date = get_valid_date()

    with open(EXPENSE_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=EXPENSE_FIELDS)
        writer.writerow({
            "id": generate_id(),
            "date": transaction_date,
            "description": description,
            "category": category,
            "amount": f"{amount:.2f}"
        })
    print("Expense saved successfully.")


def add_income():
    print("\n--- Add Income ---")
    source = input("Income source: ").strip()
    if not source:
        print("Income source cannot be empty.")
        return

    amount = get_valid_amount()
    transaction_date = get_valid_date()

    with open(INCOME_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=INCOME_FIELDS)
        writer.writerow({
            "id": generate_id(),
            "date": transaction_date,
            "source": source,
            "amount": f"{amount:.2f}"
        })
    print("Income saved successfully.")


def display_transactions():
    expenses = read_records(EXPENSE_FILE)
    incomes = read_records(INCOME_FILE)

    print("\n--- EXPENSES ---")
    if not expenses:
        print("No expenses recorded.")
    else:
        for item in expenses:
            print(
                f"ID: {item['id']} | {item['date']} | "
                f"{item['description']} | {item['category']} | "
                f"Rs. {float(item['amount']):.2f}"
            )

    print("\n--- INCOME ---")
    if not incomes:
        print("No income recorded.")
    else:
        for item in incomes:
            print(
                f"ID: {item['id']} | {item['date']} | "
                f"{item['source']} | Rs. {float(item['amount']):.2f}"
            )


def delete_transaction():
    print("\n1. Delete an expense")
    print("2. Delete an income record")
    choice = input("Choose: ").strip()

    if choice == "1":
        filename, fields = EXPENSE_FILE, EXPENSE_FIELDS
    elif choice == "2":
        filename, fields = INCOME_FILE, INCOME_FIELDS
    else:
        print("Invalid choice.")
        return

    records = read_records(filename)
    if not records:
        print("There are no records to delete.")
        return

    record_id = input("Enter the exact transaction ID: ").strip()
    remaining = [record for record in records if record["id"] != record_id]

    if len(remaining) == len(records):
        print("No transaction found with that ID.")
        return

    write_records(filename, fields, remaining)
    print("Transaction deleted.")


def set_budget():
    print("\n--- Set Budget ---")
    month = get_valid_month()
    print("1. Overall monthly budget")
    print("2. Category-wise monthly budget")
    choice = input("Choose budget type: ").strip()

    if choice == "1":
        category = "ALL"
    elif choice == "2":
        category = choose_category()
    else:
        print("Invalid choice.")
        return

    limit = get_valid_amount()
    budgets = read_records(BUDGET_FILE)
    updated = False

    for budget in budgets:
        if budget["month"] == month and budget["category"] == category:
            budget["limit"] = f"{limit:.2f}"
            updated = True
            break

    if not updated:
        budgets.append({
            "month": month,
            "category": category,
            "limit": f"{limit:.2f}"
        })

    write_records(BUDGET_FILE, BUDGET_FIELDS, budgets)
    print(f"{category} budget for {month} saved.")


def get_month_transactions(month):
    expenses = [
        item for item in read_records(EXPENSE_FILE)
        if item["date"].startswith(month)
    ]
    incomes = [
        item for item in read_records(INCOME_FILE)
        if item["date"].startswith(month)
    ]
    return expenses, incomes


def monthly_summary():
    print("\n--- Monthly Summary ---")
    month = get_valid_month()
    expenses, incomes = get_month_transactions(month)

    total_expense = sum(float(item["amount"]) for item in expenses)
    total_income = sum(float(item["amount"]) for item in incomes)
    balance = total_income - total_expense

    print(f"\nMonth: {month}")
    print(f"Total income:   Rs. {total_income:.2f}")
    print(f"Total expenses: Rs. {total_expense:.2f}")
    print(f"Net balance:   Rs. {balance:.2f}")

    if balance < 0:
        print("Insight: Expenses are higher than recorded income.")
    elif balance == 0:
        print("Insight: Income and expenses are equal.")
    else:
        print("Insight: Recorded income is higher than expenses.")


def category_analysis():
    print("\n--- Category-wise Analysis ---")
    month = get_valid_month()
    expenses, _ = get_month_transactions(month)

    totals = {}
    for item in expenses:
        category = item["category"]
        totals[category] = totals.get(category, 0) + float(item["amount"])

    if not totals:
        print("No expenses found for this month.")
        return

    grand_total = sum(totals.values())
    print(f"\nCategory analysis for {month}")
    print(f"{'Category':<18}{'Amount (Rs.)':>15}{'Share':>12}")
    print("-" * 45)

    for category, amount in sorted(totals.items(), key=lambda pair: pair[1], reverse=True):
        share = (amount / grand_total) * 100
        print(f"{category:<18}{amount:>15.2f}{share:>11.1f}%")

    highest_category = max(totals, key=totals.get)
    print(f"\nHighest spending category: {highest_category}")
    print(f"Amount: Rs. {totals[highest_category]:.2f}")


def check_budgets():
    print("\n--- Budget Status ---")
    month = get_valid_month()
    expenses, _ = get_month_transactions(month)
    budgets = [
        item for item in read_records(BUDGET_FILE)
        if item["month"] == month
    ]

    if not budgets:
        print("No budgets have been set for this month.")
        return

    category_totals = {}
    for item in expenses:
        category = item["category"]
        category_totals[category] = (
            category_totals.get(category, 0) + float(item["amount"])
        )

    total_spent = sum(category_totals.values())

    for budget in budgets:
        category = budget["category"]
        limit = float(budget["limit"])

        if category == "ALL":
            spent = total_spent
            label = "Overall"
        else:
            spent = category_totals.get(category, 0)
            label = category

        percentage = (spent / limit) * 100

        print(f"\n{label} budget")
        print(f"Limit: Rs. {limit:.2f}")
        print(f"Spent: Rs. {spent:.2f}")
        print(f"Used:  {percentage:.1f}%")

        if spent > limit:
            print(f"ALERT: Budget exceeded by Rs. {spent - limit:.2f}.")
        elif percentage >= 80:
            print(f"WARNING: Only Rs. {limit - spent:.2f} remains.")
        else:
            print(f"Within budget. Rs. {limit - spent:.2f} remains.")


def show_menu():
    print("\n" + "=" * 48)
    print("       PERSONAL EXPENSE & BUDGET ANALYZER")
    print("=" * 48)
    print("1. Add income")
    print("2. Add expense")
    print("3. View all transactions")
    print("4. Delete a transaction")
    print("5. Set overall/category budget")
    print("6. View monthly summary")
    print("7. Category-wise expense analysis")
    print("8. Check budget status")
    print("9. Exit")


def main():
    initialize_files()
    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_income()
        elif choice == "2":
            add_expense()
        elif choice == "3":
            display_transactions()
        elif choice == "4":
            delete_transaction()
        elif choice == "5":
            set_budget()
        elif choice == "6":
            monthly_summary()
        elif choice == "7":
            category_analysis()
        elif choice == "8":
            check_budgets()
        elif choice == "9":
            print("Thank you for using the Personal Expense and Budget Analyzer.")
            break
        else:
            print("Invalid menu choice. Enter a number from 1 to 9.")


if __name__ == "__main__":
    main()
