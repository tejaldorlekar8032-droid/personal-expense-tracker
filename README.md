# Personal Expense Tracker with CSV

## Project Description

Personal Expense Tracker is a beginner-friendly Python application that helps users record, manage, and track their daily expenses. It stores expense records in a CSV file for permanent storage.

## Features

- Add new expenses with date, category, description, and amount.
- View all expenses in table format.
- Filter expenses by category.
- Filter expenses by month.
- Display category-wise expense summaries.
- Calculate the grand total of expenses.
- Find the biggest single expense.
- Automatically save data in a CSV file.

## Technologies Used

- Python 3
- CSV Module
- Datetime Module
- VS Code

## Project Structure

```text
Personal Expense Tracker/
│
├── expense_tracker.py
├── expenses.csv
└── README.md
```

## How to Run the Project

1. Install Python 3.10 or newer.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

```bash
py expense_tracker.py
```

5. Select an option from the main menu.
6. Add, view, filter, or summarize expenses.

## CSV File Format

All expense records are stored in `expenses.csv`.

Example:

```csv
date,category,description,amount
2026-12-02,Food,Lunch,120
2026-12-02,Travel,Bus,50
2026-12-03,Study,Books,300
```

## Sample Menu

```text
PERSONAL EXPENSE TRACKER

1. Add Expense
2. View All Expenses
3. Filter Expenses
4. Expense Summary
5. Exit
```

## Learning Outcomes

- Understanding Python functions.
- Reading and writing CSV files.
- Using dictionaries and lists.
- Validating dates and amounts.
- Filtering and grouping data.
- Calculating totals using Python.

## Conclusion

This project helped me understand Python file handling, CSV operations, data validation, and basic data management through a practical application.
