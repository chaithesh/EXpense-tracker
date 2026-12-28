import sqlite3


def get_connection():

    connection = sqlite3.connect("expenses.db")

    return connection


def create_table(connection):

    cursor = connection.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS expenses(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Title TEXT,
            Amount REAL,
            Category TEXT,
            Date TEXT
        )
    """
    )

    connection.commit()