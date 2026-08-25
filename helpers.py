# this file has helper functions
# each function connects to the database
# and runs sql commands

import sqlite3

def get_all_riddles():
    db_connection = sqlite3.connect("database.db")
    db_cursor = db_connection.cursor()

    all_riddles = db_cursor.execute("SELECT * FROM riddles").fetchall()

    db_connection.close()

    return all_riddles


def get_one_riddle(riddle_id):
    db_connection = sqlite3.connect("database.db")
    db_cursor = db_connection.cursor()

    one_riddle = db_cursor.execute("SELECT * FROM riddles where id = ?", (riddle_id,)).fetchone()

    db_connection.close()

    return one_riddle

def get_random_riddle(num): 
    conn = sqlite3.connect('database.db') # connect to database
    conn.row_factory = sqlite3.Row  #converts row to dictionary object

    random_riddles = conn.execute(
       f"""
        SELECT *
        from riddles
        ORDER BY random()
        limit ?""",(num,)
    ).fetchall()

 
    conn.commit()
    conn.close()

    return random_riddles

def get_riddles_difficulty(difficulty):
    db_connection = sqlite3.connect("database.db")
    db_cursor = db_connection.cursor()

    riddles = db_cursor.execute("SELECT * FROM riddles where difficulty = ?", (difficulty,)).fetchall()

    db_connection.close()

    return riddles

def update_riddle_guessed(riddle_id, is_correct):
    db_connection = sqlite3.connect("database.db")
    db_cursor = db_connection.cursor()

    db_cursor.execute(f"UPDATE riddles set total_guesses = total_guesses + 1  where id = ? ", (riddle_id ,))

    if is_correct == True:
        db_cursor.execute(f"UPDATE riddles set correct_guesses = correct_guesses + 1  where id = ? ", (riddle_id ,))


    db_connection.commit()
    db_connection.close()


if __name__ == "__main__":
    # run python helpers.py to test your helper functions
    # use comments to test section by section

    # gets all Riddles from db and prints each ID and question
    all_riddles = get_all_riddles()
    print(all_riddles)
