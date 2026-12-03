# Personal Expense and Budget Analyzer

**Course:** 2026CSAE100 – Computational Thinking and Programming  
**Academic year:** 2026–27  
**Interface:** Terminal / command line  
**Storage:** CSV files  
**Python level:** Basic Python

## Project purpose
The program helps a user record income and expenses, organize expenses into categories, set monthly overall and category-wise budgets, and review monthly spending.

## Features
1. Add income records.
2. Add expense records with a category, date and description.
3. View saved income and expenses.
4. Delete a transaction using its ID.
5. Set an overall monthly budget.
6. Set category-wise monthly budgets.
7. Calculate monthly income, expenses and net balance.
8. Analyse category totals and identify the highest-spending category.
9. Check budget use and display warnings at 80% or above and alerts when a budget is exceeded.

## Requirements
- Python 3
- No third-party packages are required. The program uses Python's built-in `csv`, `os` and `datetime` modules.

## Run
Open a terminal in this folder and run:

```bash
python main.py
```

CSV files are kept in the `data` folder. The program creates them with headers if they do not exist.

## Data format
- `data/expenses.csv`: id, date, description, category, amount
- `data/income.csv`: id, date, source, amount
- `data/budgets.csv`: month, category, limit

For an overall budget, the category field is stored as `ALL`.

## Important notes
- Dates use `YYYY-MM-DD`; pressing Enter while entering a transaction date uses today's date.
- Months use `YYYY-MM`.
- Amounts must be positive numbers.
- Budget warning thresholds (80% and 100%) are design choices for this project.
- This is a learning project, not a banking or accounting application.

## Team
- Arpit Kumar – S26CSEU2381
- Akash Maurya – S26CSEU2378
- Paras – S23CSEU2336
- Chiransh Mehra – S26CSEU2375

Update the team details if any spelling, enrollment ID, batch or section needs correction.
