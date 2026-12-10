from expense import Expense


class CliUserInterface:

    def __init__(self, expense_service):
        self.expense_service = expense_service

    def process_menu_choices(self):

        while True:
            print("\nWelcome to the Expense Tracker!")
            print("1. Add Expense")
            print("2. View Expenses")
            print("3. Exit")

            choice = input("Please enter your choice: ")

            if choice == "1":
                self.add_expense()

            elif choice == "2":
                self.view_expenses()

            elif choice == "3":
                print("Thank you for using the Expense Tracker!")
                break

            else:
                self.invalid_menu_choice()
    # creatinggg

    def create_expense_file(self) -> None:

        filename = input("Enter filename to create: ")

        self.expense_service.create_expense_file(
            filename=filename
        )

    # Create a method to add an expense

    def add_expense(self):

        try:
            expense_name = input("Expense Name: ")
            categories = ["Food", "Transport", "Home", "Entertainment", "Miscellaneous"]

            for i, category in enumerate(categories):
                print(f"{i + 1}. {category}")

            choice = int(input("Category: "))
            if choice < 1 or choice > len(categories):
                print("Invalid category. DO IT AGAIN.")
                return

            expense_category = categories[choice - 1]
            expense_amount = float(input("Amount: "))

            expense = Expense(
                expense_name,
                expense_category,
                expense_amount
            )

            print("\n1. File")
            print("2. Database")
            print("3. Both")

            storage_choice = input("Save expense to: ")

            if storage_choice in ["1", "2", "3"]:
                self.expense_service.save_expense(
                    expense, storage_choice
                )
            else:
                print("Invalid storage choice.")

        except Exception as e:
            print(f"Problem adding expense: {e}")

    def view_expenses(self):
        print("\n1. File")
        print("2. Database")

        choice = input("View expenses from: ")

        expenses = self.expense_service.get_expenses(choice)

        for expense in expenses:
            print(expense)

    def invalid_menu_choice(self):
        print("Invalid menu choice. Please try again.")