import pandas as pd
import matplotlib.pyplot as plt
from database.db_connection import create_connection
from database.queries import FETCH_ALL_EXPENSES_QUERY


def generate_analytics():

    try:
        connection = create_connection()

        if connection is None:
            print("Database connection failed.")
            return

        query_result = pd.read_sql(
            FETCH_ALL_EXPENSES_QUERY,
            connection
        )

        if query_result.empty:
            print("No expense data found.")
            return

        print("\n===== Expense Analytics =====\n")

        # Total Spending
        total_spending = query_result["amount"].sum()

        print(f"Total Spending: ₹{total_spending}")

        # Category-wise Spending
        print("\nCategory-wise Spending:\n")

        category_summary = (
            query_result
            .groupby("category")["amount"]
            .sum()
        )

        print(category_summary)

        # Highest Spending Category
        highest_category = category_summary.idxmax()

        highest_amount = category_summary.max()

        print("\nHighest Spending Category:")

        print(f"{highest_category} → ₹{highest_amount}")

                # Pie Chart

        plt.figure(figsize=(6, 6))

        category_summary.plot(
            kind="pie",
            autopct="%1.1f%%"
        )

        plt.title("Category-wise Expense Distribution")

        plt.ylabel("")

        plt.savefig(
            "charts/generated_charts/category_distribution.png"
        )

        plt.close()

        # Bar Chart

        plt.figure(figsize=(8, 5))

        category_summary.plot(
            kind="bar"
        )

        plt.title("Category-wise Spending")

        plt.xlabel("Category")

        plt.ylabel("Amount")

        plt.xticks(rotation=0)

        plt.savefig(
            "charts/generated_charts/category_spending_bar.png"
        )

        plt.close()

        print("\nCharts generated successfully.")

        connection.close()

    except Exception as error:
        print(f"Error: {error}")