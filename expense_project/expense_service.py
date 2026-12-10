
class ExpenseService:

    # Initialize the service with file storage
    def __init__(self, file_persister):
        self.file_persister = file_persister

    # Save the expense based on the user's choice
    def save_expense(self, expense, storage_choice):

        if storage_choice == "1":
            self.file_persister.save_expense(expense)

        elif storage_choice == "2":
            print("Database storage will be added later.")

        elif storage_choice == "3":
            self.file_persister.save_expense(expense)
            print("Database storage will be added later.")

    # Create an expense file
    def create_expense_file(self, filename: str) -> None:
        self.file_persister.create_expense_file(filename)

    # Retrieve saved expenses
    def get_expenses(self):
        return self.file_persister.load_expenses()
