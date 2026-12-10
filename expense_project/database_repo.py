
from expense import Expense
from database import DatabaseConnection


class DatabasePersister:

    def __init__(self):
        self.database = DatabaseConnection()

    def save_expense(self, expense: Expense) -> None:
        connection = self.database.connect()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT category_id FROM categories WHERE category_name = %s",
            (expense.category,)
        )

        result = cursor.fetchone()

        if result:
            category_id = result[0]

            cursor.execute(
                "INSERT INTO expenses (name, amount, category_id) VALUES (%s, %s, %s)",
                (expense.name, expense.amount, category_id)
            )

            connection.commit()
            print("Expense saved!")

        else:
            print("Category not found.")

        cursor.close()
        connection.close()

    def load_expenses(self) -> list:
        connection = self.database.connect()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT expenses.name, categories.category_name, expenses.amount
            FROM expenses
            JOIN categories
            ON expenses.category_id = categories.category_id
        """)

        rows = cursor.fetchall()

        expenses = []
        for row in rows:
            expense = Expense(row[0], row[1], float(row[2]))
            expenses.append(expense)

        cursor.close()
        connection.close()

        return expenses
