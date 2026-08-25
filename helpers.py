# this file has helper functions
# each function connects to the database
# and runs sql commands

import sqlite3

def get_all_riddles():
    db_connection = sqlite3.connect("database.db")
    db_cursor = db_connection.cursor()

    all_riddles = db_cursor.execute(
        """
        SELECT *
        FROM riddles
        """
    ).fetchall()

    db_connection.close()

    return all_riddles


def get_one_riddle(riddle_id):
    db_connection = sqlite3.connect("database.db")
    db_cursor = db_connection.cursor()

    one_riddle = db_cursor.execute("SELECT * FROM riddles where id = ?", (riddle_id,)).fetchone()

    db_connection.close()

    return one_riddle


def search(column_name, value):
    db_connection = sqlite3.connect("database.db")
    db_cursor = db_connection.cursor()
    
    one_riddle = db_cursor.execute(f"SELECT * FROM riddles where {column_name} = ?", (value,)).fetchall()

    db_connection.close()

    return one_riddle


def increment_riddle_column(riddle_id, column_name): 
    db_connection = sqlite3.connect("database.db")
    db_cursor = db_connection.cursor()

    db_cursor.execute(f"UPDATE riddles set {column_name} = {column_name} + 1  where id = ? ", (riddle_id ,))

    db_connection.commit()
    db_connection.close()


def get_random_riddles(num):
    return


if __name__ == "__main__":
    # -- run python helpers.py to test your helper functions
    # use comments to test section by section

    increment_riddle_column(1, 'total_guesses')

    # print(search('difficulty','hard'))

    print(get_one_riddle(1)) 

    # gets all Riddles from db and prints each ID and question
    # all_riddles = get_all_riddles()
    # print(all_riddles)
    # for riddle in all_riddles:
    #     print(riddle["id"], riddle["question"])
