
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
                self.exit_program()
                break

            else:
                self.invalid_menu_choice()

    def add_expense(self):
        print("\nAdd New Expense")

        expense = {
            "date": input("Enter expense date: "),
            "category": input("Enter expense category: "),
            "amount": float(input("Enter expense amount: "))
        }

        print("\nChoose where to save your expense:")
        print("1. File")
        print("2. Database")
        print("3. Both")

        storage_choice = input("Select an option: ")

        self.expense_service.save_expense(
            expense, storage_choice
        )

    def view_expenses(self):
        print("\nViewing Expenses...")

        expenses = self.expense_service.get_expenses()

        for expense in expenses:
            print(expense)

    def exit_program(self):
        print("Thank you for using the Expense Tracker!")

    def invalid_menu_choice(self):
        print("Invalid menu choice. Please try again.")
