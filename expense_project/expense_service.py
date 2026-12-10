class ExpenseService:

    def __init__(self, file_persister, database_persister):
        self.file_persister = file_persister
        self.database_persister = database_persister

    def save_expense(self, expense, storage_choice):

        if storage_choice == "1":
            self.file_persister.save_expense(expense)

        elif storage_choice == "2":
            self.database_persister.save_expense(expense)

        elif storage_choice == "3":
            self.file_persister.save_expense(expense)
            self.database_persister.save_expense(expense)

    def create_expense_file(self, filename: str) -> None:
        self.file_persister.create_expense_file(filename)

    def get_expenses(self, storage_choice="1"):
        if storage_choice == "2":
            return self.database_persister.load_expenses()

        return self.file_persister.load_expenses()