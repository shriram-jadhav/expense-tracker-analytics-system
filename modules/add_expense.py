from database.db_connection import create_connection
from database.queries import INSERT_EXPENSE_QUERY
from datetime import datetime


def add_expense():
    """
    Add a new expense to the database.
    """

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        category = input("Enter category: ").strip()

        if not category:
            print("Category cannot be empty.")
            return

        description = input("Enter description: ").strip()

        expense_date = input(
            "Enter date (YYYY-MM-DD): "
        ).strip()

        # Validate date format

        try:
            datetime.strptime(
                expense_date,
                "%Y-%m-%d"
            )

        except ValueError:
            print("Invalid date format.")
            return
        

        connection = create_connection()

        if connection is None:
            print("Database connection failed.")
            return

        cursor = connection.cursor()

        expense_data = (
            amount,
            category,
            description,
            expense_date
        )

        cursor.execute(INSERT_EXPENSE_QUERY, expense_data)

        connection.commit()

        print("Expense added successfully.")

        cursor.close()
        connection.close()

    except ValueError:
        print("Invalid amount entered.")

    except Exception as error:
        print(f"Error: {error}")