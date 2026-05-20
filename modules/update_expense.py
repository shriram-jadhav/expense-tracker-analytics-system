from database.db_connection import create_connection
from database.queries import UPDATE_EXPENSE_QUERY


def update_expense():

    try:
        expense_id = int(input("Enter Expense ID to update: "))

        amount = float(input("Enter new amount: "))
        category = input("Enter new category: ")
        description = input("Enter new description: ")
        expense_date = input("Enter new date (YYYY-MM-DD): ")

        connection = create_connection()

        if connection is None:
            print("Database connection failed.")
            return

        cursor = connection.cursor()

        updated_data = (
            amount,
            category,
            description,
            expense_date,
            expense_id
        )

        cursor.execute(UPDATE_EXPENSE_QUERY, updated_data)

        connection.commit()

        if cursor.rowcount > 0:
            print("Expense updated successfully.")
        else:
            print("Expense ID not found.")

        cursor.close()
        connection.close()

    except ValueError:
        print("Invalid input.")

    except Exception as error:
        print(f"Error: {error}")