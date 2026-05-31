import sqlite3 as sq3


def get_connection(db_name: str):
    try:
        return sq3.connect(db_name)
    except Exception as e:
        print(f"Error: {e}")
        raise


def create_level_leaderboard(connection, level_num: str):
    query = f"""
    CREATE TABLE IF NOT EXISTS {level_num}(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user TEXT NOT NULL,
        moves INTEGER NOT NULL
    )
"""
    try:
        with connection:
            connection.execute(query)
    except Exception as e:
        print(f"Error: {e}")
        raise


def insert_user(connection, level_num: str, user: str, moves: int):
    query = f'INSERT INTO {level_num} (user, moves) VALUES (?, ?)'
    try:
        with connection:
            connection.execute(query, (user, moves))
        print(f'User: {user}, Moves: {moves} added to leaderboards')
    except Exception as e:
        print(f"Error: {e}")
        raise


def output_leaderboard(cursor, level_num: str):
    try:
        cursor.execute(f"""
        SELECT user, moves
        FROM {level_num}
        ORDER BY moves ASC
    """)
        rows = cursor.fetchall()
        users = []
        for user, move in rows:
            users.append((user, move))
        return users
    except Exception as e:
        print(f'Error: {e}')
        return []


def clear_level_leaderboard(connection, level_num: str):
    query = f'DROP TABLE IF EXISTS {level_num}'
    try:
        with connection:
            connection.execute(query)
            print(f'Table {level_num} has been deleted')
    except Exception as e:
        print(f'Error: {e}')
        raise
