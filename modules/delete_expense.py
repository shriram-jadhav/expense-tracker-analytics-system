from database.db_connection import create_connection
from database.queries import DELETE_EXPENSE_QUERY


def delete_expense():

    try:
        expense_id = int(input("Enter Expense ID to delete: "))

        connection = create_connection()

        if connection is None:
            print("Database connection failed.")
            return

        cursor = connection.cursor()

        cursor.execute(DELETE_EXPENSE_QUERY, (expense_id,))

        connection.commit()

        if cursor.rowcount > 0:
            print("Expense deleted successfully.")
        else:
            print("Expense ID not found.")

        cursor.close()
        connection.close()

    except ValueError:
        print("Invalid ID entered.")

    except Exception as error:
        print(f"Error: {error}")