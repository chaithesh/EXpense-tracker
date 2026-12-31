def show_expenses(connection):

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM expenses")
    data = cursor.fetchall()

    print("------All the Expenses-----")

    for serial_no, expense in enumerate(data,start=1):
        print(
            serial_no,
            expense[1],
            expense[2],
            expense[3],
            expense[4]
        )

        print("---------------------------")



def category_data(connection):

    cursor = connection.cursor()

    cursor.execute("""
              SELECT Category, SUM(Amount)
              FROM expenses
              GROUP BY Category
""")

    category_details = cursor.fetchall()

    for category , total in category_details:
        print(category," : ",total)


def total_expenses(connection):

    cursor =  connection.cursor()

    cursor.execute("""
          SELECT SUM(Amount)
          FROM expenses
""")

    result = cursor.fetchone()

    print("Total expenses: ",result[0] or 0)