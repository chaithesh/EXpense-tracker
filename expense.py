def add_expense(connection):

    print("-------Add expense-------")


    title = input("Enter Title: ")
    amount = float(input("Enter amount: "))
    category = input("Enter the Category: ")
    date = input("Enter Date: ")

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