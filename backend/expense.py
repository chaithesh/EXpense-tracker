def add_expense(connection):

    print("-------Add expense-------")


    title = input("Enter Title: ")
    amount = float(input("Enter amount: "))
    category = input("Enter the Category: ")
    date = input("Enter expense date (YYYY-MM-DD): ")

    expense = {
        "title": title,
        "amount":amount,
        "category":category,
        "date":date
    }


    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO expenses(Title, Amount, Category, Date)
        VALUES (?, ?, ?, ?)
    """, (
        expense["title"],
        expense["amount"],
        expense["category"],
        expense["date"]
    )
    )



    connection.commit()

    print("Expense Added Succesfully")



def remove_expense(connection):

    # print("Enter the serial no  to delete : ")
    expense_id = int(input("Enter Expense ID: "))

    cursor = connection.cursor()

    cursor.execute("""SELECT * FROM expenses""")
    
    data = cursor.fetchall()

    if 1<= expense_id <= len(data):

        selected_exp = data[expense_id -1]
        database_id = selected_exp[0]

    

        cursor.execute("""
         DELETE FROM expenses
         WHERE  ID = ?;
          """,(database_id,))
 
        connection.commit()

        print("Expense Deleted Succesfully")


def update_expense(connection):

    cursor = connection.cursor()

    cursor.execute("""SELECT * FROM expenses""")

    data = cursor.fetchall()

    serial_number = int(input("Enter Serial Number: "))

    if 1 <= serial_number <= len(data):

        selected_expense = data[serial_number - 1]
        print("Selected Expense: ", selected_expense)

        selected_database_id = selected_expense[0]

        new_title = input("Enter new title: ")
        new_amount = float(input("Enter new amount: "))
        new_category = input("Enter new category: ")
        new_date = input("Enter new date: ")

        cursor.execute("""
             UPDATE expenses
             SET Title = ?, Amount = ? , Category = ?, Date = ?  
             WHERE id = ?
        """,(new_title,new_amount,new_category,new_date,selected_database_id))

        connection.commit()
        print("------Expense updated succesfully-------")


def date_arrange(connection):

    cursor = connection.cursor()

    cursor.execute("""
       SELECT * FROM expenses
       ORDER BY date ASC;
    """)  

    expense_according_month = cursor.fetchall()
   
    for expense in expense_according_month:
        print(expense)

        

      
    
    