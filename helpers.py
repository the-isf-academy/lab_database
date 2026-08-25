# this file contains helper functions to query and modify the database

import sqlite3

def get_all_riddles():
    """Queries database and returns all riddles"""

    db_connection = sqlite3.connect("database.db")
    db_cursor = db_connection.cursor()

    all_riddles = db_cursor.execute("SELECT * FROM riddles").fetchall()

    db_connection.close()

    return all_riddles


if __name__ == "__main__":
    # run python helpers.py to test your helper functions

    # gets all Riddles from db
    all_riddles = get_all_riddles()
    print(all_riddles)

    print()

    # prints each Riddle's ID and question, one by one
    for riddle in all_riddles:
        print(riddle[0], riddle[1])