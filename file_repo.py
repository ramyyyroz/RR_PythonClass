import json

class FilePersister:

    def __init__(self):
        self.active_expense_file = None

    def create_expense_file(self, filename: str) -> None:
        self.active_expense_file = filename

        print(f"Creating expense file: {filename}")

    def save_expense(self, expense: dict) -> None:
        if not self.active_expense_file:
            print("No active expense file. Please create one first.")
            return

        try:
            with open(self.active_expense_file, 'a') as f:
                json.dump(expense, f)
                f.write("\n")
            print(f"Saved expense to {self.active_expense_file}")
        except Exception as e:
            print(f"Error saving expense: {e}")
