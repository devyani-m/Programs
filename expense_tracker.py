import csv
import os
from datetime import datetime

CSV_FILE = "expenses.csv"
FIELDS = ["date", "category", "description", "amount"]
DATE_FORMAT = "%Y-%m-%d"

def parse_date(text):
    """Return a normalised YYYY-MM-DD string, or raise ValueError."""
    return datetime.strptime(text.strip(), DATE_FORMAT).strftime(DATE_FORMAT)

def parse_amount(text):
    """Return a positive float, or raise ValueError."""
    amount = float(text.strip())
    if amount <= 0:
        raise ValueError("amount must be greater than zero")
    return round(amount, 2)

def load_expenses(path=CSV_FILE):
    """Read all expenses. Bad rows are skipped with a warning."""
    expenses = []
    if not os.path.exists(path):
        return expenses

    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
       
        for row in reader:
            try:
                expenses.append({
                    "date": parse_date(row["date"]),
                    "category": row["category"].strip().title(),
                    "description": row["description"].strip(),
                    "amount": parse_amount(row["amount"]),
                })
            except (ValueError, KeyError, AttributeError, TypeError) as err:
                print(f"  Skipping bad row at line {reader.line_num}: {err}")
    return expenses

def append_expense(expense, path=CSV_FILE):
    """Append one expense, writing the header if the file is new/empty."""
    needs_header = not os.path.exists(path) or os.path.getsize(path) == 0
    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if needs_header:
            writer.writeheader()
        writer.writerow(expense)


def add_expense():
    print("\n-- Add expense --")
    try:
        date_text = input(f"Date (YYYY-MM-DD, blank = today): ").strip()
        date = parse_date(date_text) if date_text else datetime.now().strftime(DATE_FORMAT)
        category = input("Category (e.g. Food, Transport): ").strip().title()
        if not category:
            raise ValueError("category cannot be empty")
        description = input("Description: ").strip()
        amount = parse_amount(input("Amount: "))
    except ValueError as err:
        print(f"  Not saved: {err}")
        return

    append_expense({"date": date, "category": category,
                    "description": description, "amount": amount})
    print(f"  Saved: {date} | {category} | {description} | {amount:.2f}")


def print_table(expenses):
    if not expenses:
        print("  No expenses to show.")
        return
    print(f"\n  {'Date':<12}{'Category':<14}{'Description':<24}{'Amount':>10}")
    print("  " + "-" * 60)
    for e in expenses:
        print(f"  {e['date']:<12}{e['category']:<14}{e['description'][:22]:<24}{e['amount']:>10.2f}")
    print("  " + "-" * 60)
    print(f"  {len(expenses)} expense(s), total {sum(e['amount'] for e in expenses):.2f}")


def view_expenses():
    print("\n-- All expenses (newest first) --")
    print_table(sorted(load_expenses(), key=lambda e: e["date"], reverse=True))


def filter_expenses():
    print("\n-- Filter expenses --")
    expenses = load_expenses()
    category = input("Category (blank = any): ").strip().title()
    start = input("From date YYYY-MM-DD (blank = any): ").strip()
    end = input("To date YYYY-MM-DD (blank = any): ").strip()
    try:
        start = parse_date(start) if start else None
        end = parse_date(end) if end else None
    except ValueError:
        print("  Invalid date. Use YYYY-MM-DD.")
        return

    result = [
        e for e in expenses
        if (not category or e["category"] == category)
        and (not start or e["date"] >= start)
        and (not end or e["date"] <= end)
    ]
    print_table(sorted(result, key=lambda e: e["date"]))

def show_summary():
    print("\n-- Category summary --")
    expenses = load_expenses()
    if not expenses:
        print("  No expenses yet.")
        return

    totals = {}
    for e in expenses:
        totals.setdefault(e["category"], []).append(e["amount"])

    grand_total = sum(e["amount"] for e in expenses)
    print(f"\n  {'Category':<14}{'Count':>6}{'Total':>10}{'Average':>10}{'Max':>10}{'Share':>8}")
    print("  " + "-" * 58)
    for cat, amounts in sorted(totals.items(), key=lambda kv: sum(kv[1]), reverse=True):
        total = sum(amounts)
        print(f"  {cat:<14}{len(amounts):>6}{total:>10.2f}{total / len(amounts):>10.2f}"
              f"{max(amounts):>10.2f}{total / grand_total * 100:>7.1f}%")
    print("  " + "-" * 58)
    print(f"  {'ALL':<14}{len(expenses):>6}{grand_total:>10.2f}")



MENU = """
=== Expense Tracker ===
1. Add expense
2. View all expenses
3. Filter expenses
4. Category summary
5. Quit
"""


def main():
    actions = {"1": add_expense, "2": view_expenses,
               "3": filter_expenses, "4": show_summary}
    while True:
        print(MENU)
        try:
            choice = input("Choose 1-5: ").strip()
        except EOFError:
            break
        if choice == "5":
            print("Goodbye!")
            break
        action = actions.get(choice)
        if action:
            action()
        else:
            print("  Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
