from database.db_connection import create_connection
from database.queries import VIEW_EXPENSES_QUERY


def view_expenses():
    """
    Fetch and display all expenses.
    """

    try:
        connection = create_connection()

        if connection is None:
            print("Database connection failed.")
            return

        cursor = connection.cursor()

        cursor.execute(VIEW_EXPENSES_QUERY)

        expenses = cursor.fetchall()

        if not expenses:
            print("No expense records found.")
            return

        print("\n===== Expense Records =====\n")

        for expense in expenses:
            print(f"""
ID: {expense[0]}
Amount: ₹{expense[1]}
Category: {expense[2]}
Description: {expense[3]}
Expense Date: {expense[4]}
Created At: {expense[5]}
-----------------------------
""")

        cursor.close()
        connection.close()

    except Exception as error:
        print(f"Error: {error}")