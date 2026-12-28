from itertools import count 
import aiohttp
import asyncio
import requests
import sqlite3


connection  = sqlite3.connect("expenses.db")

cursor = connection.cursor()

cursor.execute("""
            CREATE TABLE IF NOT EXISTS expenses(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Title TEXT,
            Amount REAL,
            Category TEXT,
            Date TEXT
            )
"""),

def add_expenses():

    print("Welcome to Smart Expense Tracker")

    title = input("Enter title: ")
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")
    Date = input("Enter Date: ")

expenses = [
    {
        
        "title": title,
        "amount": amount,
        "category": category,
        "Date": Date
    },
     
]

print(expenses)

for expense in expenses:
     cursor.execute("""
               INSERT INTO expenses(Title,Amount,Category,Date)
               VALUES(?,?,?,?)
""",(expense["title"],expense["amount"],expense["category"],expense["Date"]))


my_dict = {}
cursor.execute("SELECT * FROM expenses")
data = cursor.fetchall()


for ele in expenses:
    if ele["category"] not in my_dict:
        my_dict[ele["category"]] = []
    my_dict[ele["category"]].append(ele["amount"])



#    this function calculates category total expense and  overal total expense amount
# def total_expense_amount():
#     total_amt = 0
#     if not data:
#         print("No expenses found.")
#         return
#     for category, expense in data:
#              print(category)
#              # print(expense)
#              category_amt = sum(expense)
#              print(category_amt)
#              total_amt += category_amt
#     print("Total Expense Amount: ", total_amt)

#  total expenses
cursor.execute("""
      SELECT Category,SUM(Amount)
      FROM expenses
      GROUP BY Category
""")

category_data = cursor.fetchall()
print(category_data)



#  data saved 
for row in data:
     print(row)    


# print(my_dict)


# total_expense_amount()


connection.commit()
connection.close()





