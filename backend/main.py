from database import get_connection , create_table
from reports import show_expenses , category_data , total_expenses
from expense import add_expense , remove_expense ,update_expense ,date_arrange

def main():

    connection = get_connection()
    create_table(connection)

    while True:
        print("1. Add Expense")
        print("2. Show Expenses")
        print("3. Show Category-wise Expenses")
        print("4. Show Total Expenses")
        print("5. Delete expense")
        print("6. Update expense")
        print("7. show expense according to date:")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense(connection)
        elif choice == "2":
            show_expenses(connection)
        elif choice == "3":
            category_data(connection)
        elif choice == "4":
            total_expenses(connection)
        elif choice == "5":
            remove_expense(connection)
        elif choice == "6":
            update_expense(connection)
        elif choice == "7":
            date_arrange(connection)
        elif choice == "8":
            break
        else:
            print("Invalid choice! Please try again.")

    connection.close()
    

if __name__ == "__main__":
    main()