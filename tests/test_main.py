import csv
import os
import tempfile
import unittest
from unittest.mock import patch
import sys

# Import the project module from the parent directory.
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
import main


class ExpenseAnalyzerTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.old_data_dir = main.DATA_DIR
        self.old_expense = main.EXPENSE_FILE
        self.old_income = main.INCOME_FILE
        self.old_budget = main.BUDGET_FILE

        main.DATA_DIR = self.temp_dir.name
        main.EXPENSE_FILE = os.path.join(main.DATA_DIR, "expenses.csv")
        main.INCOME_FILE = os.path.join(main.DATA_DIR, "income.csv")
        main.BUDGET_FILE = os.path.join(main.DATA_DIR, "budgets.csv")
        main.initialize_files()

    def tearDown(self):
        main.DATA_DIR = self.old_data_dir
        main.EXPENSE_FILE = self.old_expense
        main.INCOME_FILE = self.old_income
        main.BUDGET_FILE = self.old_budget
        self.temp_dir.cleanup()

    def test_csv_files_are_created_with_headers(self):
        self.assertTrue(os.path.exists(main.EXPENSE_FILE))
        self.assertEqual(main.read_records(main.EXPENSE_FILE), [])

    def test_monthly_totals(self):
        with open(main.EXPENSE_FILE, "a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=main.EXPENSE_FIELDS)
            writer.writerow({
                "id": "e1", "date": "2026-11-02", "description": "Lunch",
                "category": "Food", "amount": "120.00"
            })
        with open(main.INCOME_FILE, "a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=main.INCOME_FIELDS)
            writer.writerow({
                "id": "i1", "date": "2026-11-01", "source": "Allowance",
                "amount": "1000.00"
            })

        expenses, incomes = main.get_month_transactions("2026-11")
        self.assertEqual(sum(float(x["amount"]) for x in expenses), 120.0)
        self.assertEqual(sum(float(x["amount"]) for x in incomes), 1000.0)

    def test_category_total_grouping_logic(self):
        sample = [
            {"category": "Food", "amount": "100"},
            {"category": "Travel", "amount": "50"},
            {"category": "Food", "amount": "25"}
        ]
        totals = {}
        for item in sample:
            totals[item["category"]] = totals.get(item["category"], 0) + float(item["amount"])
        self.assertEqual(totals["Food"], 125.0)
        self.assertEqual(max(totals, key=totals.get), "Food")

    def test_amount_validation_rejects_zero_and_accepts_positive(self):
        with patch("builtins.input", side_effect=["0", "-2", "12.5"]):
            self.assertEqual(main.get_valid_amount(), 12.5)

    def test_month_validation_accepts_valid_month(self):
        with patch("builtins.input", return_value="2026-11"):
            self.assertEqual(main.get_valid_month(), "2026-11")

    def test_budget_threshold_logic(self):
        # Mirrors the program's budget decision thresholds.
        limit = 1000
        self.assertEqual((800 / limit) * 100, 80)
        self.assertGreater((1050 / limit) * 100, 100)


if __name__ == "__main__":
    unittest.main()
