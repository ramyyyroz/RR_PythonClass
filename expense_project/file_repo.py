
import json
from expense import Expense


class FilePersister:

    def __init__(self):
        self.active_expense_file = None

    # Create an expense file
    def create_expense_file(self, filename: str) -> None:
        self.active_expense_file = filename

        # Create the file if it does not exist
        open(filename, 'a').close()

        print(f"Creating expense file: {filename}")

    # Save an expense
    def save_expense(self, expense: Expense) -> None:
        if not self.active_expense_file:
            print("No active expense file. Please create one first.")
            return

        try:
            expense_data = {
                "name": expense.name,
                "category": expense.category,
                "amount": expense.amount
            }

            with open(self.active_expense_file, 'a') as f:
                json.dump(expense_data, f)
                f.write("\n")

            print(f"Saved expense to {self.active_expense_file}")

        except Exception as e:
            print(f"Error saving expense: {e}")

    # Load saved expenses
    def load_expenses(self) -> list:
        if not self.active_expense_file:
            print("No active expense file. Please create one first.")
            return []

        try:
            with open(self.active_expense_file, 'r') as f:
                expenses = [
                    Expense(**json.loads(line))
                    for line in f if line.strip()
                ]

            print(f"Loaded expenses from {self.active_expense_file}")
            return expenses

        except Exception as e:
            print(f"Error loading expenses: {e}")
            return []
