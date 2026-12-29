"""
CREATE TABLE users (
    user_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    username TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL
);

CREATE TABLE transcriptions (
    file_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_id INTEGER NOT NULL,
        file_name TEXT NOT NULL,
        file_path TEXT NOT NULL,
        transcript TEXT,
        duration INTEGER NOT NULL,
        created_at TIMESTAMP NOT NULL,
        updated_at 	TIMESTAMP,

    FOREIGN KEY (user_id)
        REFERENCES users(user_id)
);
"""

from getpass import getpass
import psycopg

password = getpass("PostgreSQL password: ")

connection = psycopg.connect(
    host="localhost",
    port=5432,
    dbname="transcription_db",
    user="postgres",
    password=password,
)


def check_username(username):
    cursor = connection.execute(
        """
        SELECT user_id
        FROM users
        WHERE username = %s;
        """,
        [username],
    )

    row = cursor.fetchone()

    return row is not None


def insert_login(username, password):
    cursor = connection.execute(
        """
        INSERT INTO users (username, password_hash)
        VALUES (%s, %s)
        RETURNING user_id;
        """,
        [username, password],
    )

    connection.commit()

    row = cursor.fetchone()

    return row[0]


def find_account(username):
    cursor = connection.execute(
        """
        SELECT user_id, username, password_hash
        FROM users
        WHERE username = %s;
        """,
        [username],
    )

    row = cursor.fetchone()

    if row is not None:
        return True, row
    else:
        return False, None
