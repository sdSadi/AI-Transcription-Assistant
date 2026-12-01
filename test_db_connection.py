from getpass import getpass

import psycopg

password = getpass("PostgreSQL password: ")

with psycopg.connect(
    host="localhost",
    port=5432,
    dbname="sql_course",
    user="postgres",
    password=password,
) as connection:
    title = "Unknown"

    title = "The Hobbit"
    connection.execute(
        "INSERT INTO practice_books (title) VALUES (%s);",
        [title],
    )
