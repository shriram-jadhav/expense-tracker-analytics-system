import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from database.db_connection import create_connection


st.set_page_config(
    page_title="Expense Tracker Dashboard",
    layout="wide"
)


st.title("Expense Tracker and Analytics Dashboard")


# Database Fetch Function

def fetch_expenses():

    connection = create_connection()

    query = """
    SELECT *
    FROM expenses
    """

    dataframe = pd.read_sql(query, connection)

    connection.close()

    return dataframe


# Add Expense Function

def add_expense(amount, category, description, expense_date):

    connection = create_connection()

    cursor = connection.cursor()

    query = """
    INSERT INTO expenses (
        amount,
        category,
        description,
        expense_date
    )
    VALUES (%s, %s, %s, %s)
    """

    values = (
        amount,
        category,
        description,
        expense_date
    )

    cursor.execute(query, values)

    connection.commit()

    cursor.close()
    connection.close()

# Update Expense Function

def update_expense(
    expense_id,
    amount,
    category,
    description,
    expense_date
):

    connection = create_connection()

    cursor = connection.cursor()

    query = """
    UPDATE expenses
    SET amount=%s,
        category=%s,
        description=%s,
        expense_date=%s
    WHERE id=%s
    """

    values = (
        amount,
        category,
        description,
        expense_date,
        expense_id
    )

    cursor.execute(query, values)

    connection.commit()

    cursor.close()
    connection.close()


# Delete Expense Function

def delete_expense(expense_id):

    connection = create_connection()

    cursor = connection.cursor()

    query = """
    DELETE FROM expenses
    WHERE id=%s
    """

    cursor.execute(query, (expense_id,))

    connection.commit()

    cursor.close()
    connection.close()


# Sidebar Form

st.sidebar.header("Add New Expense")

amount = st.sidebar.number_input(
    "Amount",
    min_value=1.0
)

category = st.sidebar.text_input(
    "Category"
)

description = st.sidebar.text_input(
    "Description"
)

expense_date = st.sidebar.date_input(
    "Expense Date"
)


if st.sidebar.button("Add Expense"):

    add_expense(
        amount,
        category,
        description,
        expense_date
    )

    st.sidebar.success("Expense Added Successfully")


# Fetch Data

expense_df = fetch_expenses()

# Expense Management Section

st.subheader("Manage Expenses")


if not expense_df.empty:

    expense_ids = expense_df["id"].tolist()

    selected_id = st.selectbox(
        "Select Expense ID",
        expense_ids
    )

    selected_expense = expense_df[
        expense_df["id"] == selected_id
    ].iloc[0]

    updated_amount = st.number_input(
        "Update Amount",
        value=float(selected_expense["amount"])
    )

    updated_category = st.text_input(
        "Update Category",
        value=selected_expense["category"]
    )

    updated_description = st.text_input(
        "Update Description",
        value=selected_expense["description"]
    )

    updated_date = st.date_input(
        "Update Expense Date",
        value=pd.to_datetime(
            selected_expense["expense_date"]
        )
    )

    col1, col2 = st.columns(2)

    with col1:

        if st.button("Update Expense"):

            update_expense(
                selected_id,
                updated_amount,
                updated_category,
                updated_description,
                updated_date
            )

            st.success("Expense Updated Successfully")

            st.rerun()

    with col2:

        if st.button("Delete Expense"):

            delete_expense(selected_id)

            st.success("Expense Deleted Successfully")

            st.rerun()


# Display Data

st.subheader("Expense Records")

st.dataframe(expense_df)


# Analytics

if not expense_df.empty:

    total_spending = expense_df["amount"].sum()

    st.metric(
        "Total Spending",
        f"₹{total_spending}"
    )

    category_summary = (
        expense_df
        .groupby("category")["amount"]
        .sum()
    )

    # Pie Chart

    st.subheader("Category Distribution")

    fig1, ax1 = plt.subplots()

    category_summary.plot(
        kind="pie",
        autopct="%1.1f%%",
        ax=ax1
    )

    ax1.set_ylabel("")

    st.pyplot(fig1)

    # Bar Chart

    st.subheader("Category-wise Spending")

    fig2, ax2 = plt.subplots()

    category_summary.plot(
        kind="bar",
        ax=ax2
    )

    st.pyplot(fig2)