from modules.add_expense import add_expense
from modules.view_expense import view_expenses
from modules.update_expense import update_expense
from modules.delete_expense import delete_expense
from modules.analytics import generate_analytics
from modules.export_csv import export_expenses_to_csv


def main():

    while True:

        print("\n===== Expense Tracker System =====")

        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Update Expense")
        print("4. Delete Expense")
        print("5. Generate Analytics")
        print("6. Export CSV Report")
        print("7. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            update_expense()

        elif choice == "4":
            delete_expense()

        elif choice == "5":
            generate_analytics()

        elif choice == "6":
            export_expenses_to_csv()

        elif choice == "7":
            print("Exiting application.")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()