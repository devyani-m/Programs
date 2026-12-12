# Personal Expense Tracker with CSV

A command-line program that records daily expenses by category, saves them to
`expenses.csv` so they survive restarts, and shows totals per category.

## Run

```
python expense_tracker.py
```

Requires Python 3.8+. No third-party packages (uses only `csv`, `os`, `datetime`).

## Features

| Menu option | What it does |
|---|---|
| 1. Add expense | Prompts for date, category, description, amount; validates; appends to CSV |
| 2. View all | Table of all expenses, newest first, with total |
| 3. Filter | By category and/or date range (any field can be left blank) |
| 4. Category summary | Count, total, average, max and share of spending per category |

## CSV format

```
date,category,description,amount
2026-12-01,Food,Breakfast at cafe,180.00
```

- Dates are `YYYY-MM-DD`.
- Amounts are stored as text in the file and converted to numbers (`float`) when read.
- Sample data in `expenses.csv` is made up.

## Design notes

- Files are opened with `newline=""`, as the `csv` module requires (avoids blank lines on Windows).
- Input is validated when it is read (`parse_date`, `parse_amount`), both when typing and when loading the file.
- Adding an expense appends one row instead of rewriting the file.
- The header is written only if the file is new or empty.
- Categories are normalised with `.title()` so "food" and "Food" group together.

## Problem I fixed (edit this to your own words)

While testing, a hand-edited row with an invalid date (`bad,Food,x,5`) crashed
the program when loading. I moved validation into `load_expenses` and wrapped
each row in `try/except`, so a bad row is skipped with a warning that shows its
line number, and the remaining rows still load.
