import pandas as pd

from database.db_connection import create_connection
from database.queries import EXPORT_EXPENSES_QUERY


def export_expenses_to_csv():

    try:
        connection = create_connection()

        if connection is None:
            print("Database connection failed.")
            return

        expense_dataframe = pd.read_sql(
            EXPORT_EXPENSES_QUERY,
            connection
        )

        if expense_dataframe.empty:
            print("No expense data found.")
            return

        export_path = (
            "reports/exported_reports/expense_report.csv"
        )

        expense_dataframe.to_csv(
            export_path,
            index=False
        )

        print("\nCSV report exported successfully.")

        print(f"Location: {export_path}")

        connection.close()

    except Exception as error:
        print(f"Error: {error}")