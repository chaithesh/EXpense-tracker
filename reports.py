def show_expenses(connection):

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM expenses")
    data = cursor.fetchAll()

    print("------All the Expenses-----")

    for ele in data:
        print(ele)


def category_data(connection):

    cursor = connection.cursor()

    cursor.execute("""
              SELECT Category, SUM(Amount)
              FROM expenses
              GROUP BY Category
""")

    category_details = cursor.fetchAll()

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