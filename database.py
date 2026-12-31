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
        created_at TIMESTAMP NOT NULL,
        updated_at 	TIMESTAMP,
        folder_id INTEGER

    FOREIGN KEY (user_id)
        REFERENCES users(user_id)
);

CREATE TABLE audio_metadata (
    file_id INTEGER PRIMARY KEY,
    duration INTEGER NOT NULL,
    file_size INTEGER NOT NULL,
    audio_format TEXT NOT NULL,
    bitrate INTEGER,
    sample_rate INTEGER,
    channels INTEGER,

    FOREIGN KEY (file_id)
        REFERENCES transcriptions(file_id)
        ON DELETE CASCADE
);

CREATE TABLE folders (
    folder_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_id INTEGER NOT NULL,
    folder_name TEXT NOT NULL,
    parent_folder_id INTEGER,

    FOREIGN KEY (user_id)
        REFERENCES users(user_id),

    FOREIGN KEY (parent_folder_id)
        REFERENCES folders(folder_id)
);

ALTER TABLE transcriptions
ADD CONSTRAINT fk_transcription_folder
FOREIGN KEY (folder_id)
REFERENCES folders(folder_id)
ON DELETE SET NULL;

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


def move_file(user_id, file_id, folder_id):
    try:
        connection.execute(
            """
            UPDATE transcriptions
            SET folder_id = %s
            WHERE file_id = %s AND user_id = %s;
            """,
            [folder_id, file_id, user_id],
        )

        connection.commit()
    except Exception:
        connection.rollback()
        raise


def delete_folder(user_id, folder_id):
    try:
        connection.execute(
            """
            DELETE FROM folders
            WHERE folder_id = %s AND user_id = %s;
            """,
            [folder_id, user_id],
        )

        connection.commit()

    except Exception:
        connection.rollback()
        raise


def rename_folder(user_id, folder_id, folder_name):
    try:
        connection.execute(
            """
            UPDATE folders
            SET folder_name = %s
            WHERE user_id = %s AND folder_id = %s;
            """,
            [folder_name, user_id, folder_id],
        )

        connection.commit()

    except Exception:
        connection.rollback()
        raise


def insert_folder(user_id, folder_name, parent_folder_id=None):
    try:
        cursor = connection.execute(
            """
            INSERT INTO folders (user_id, folder_name, parent_folder_id)
            VALUES (%s, %s, %s)
            RETURNING folder_id;
            """,
            [user_id, folder_name, parent_folder_id],
        )

        row = cursor.fetchone()
        connection.commit()

        return row[0]
    except Exception:
        connection.rollback()
        raise


def check_existing_user(user_id, file_path):
    cursor = connection.execute(
        """
        SELECT file_path
        FROM transcriptions
        WHERE user_id = %s AND file_path = %s
        """,
        [user_id, file_path],
    )

    row = cursor.fetchone()

    if row is None:
        return None

    return row[0]


def get_user_files(user_id):
    cursor = connection.execute(
        """
        SELECT file_id, file_name, folder_id
        FROM transcriptions
        WHERE user_id = %s
        ORDER BY file_name ASC;
        """,
        [user_id],
    )
    rows = cursor.fetchall()

    return rows


def get_user_folders(user_id):
    cursor = connection.execute(
        """
        SELECT folder_id, folder_name, parent_folder_id
        FROM folders
        WHERE user_id = %s
        ORDER BY folder_name ASC;
        """,
        [user_id],
    )
    rows = cursor.fetchall()

    return rows


def get_user_recordings(user_id):
    cursor = connection.execute(
        """
        SELECT
            transcriptions.file_name,
            transcriptions.created_at,
            audio_metadata.duration
        FROM transcriptions
        INNER JOIN audio_metadata
            ON transcriptions.file_id = audio_metadata.file_id
        WHERE transcriptions.user_id = %s
        ORDER BY transcriptions.created_at DESC;
        """,
        [user_id],
    )

    rows = cursor.fetchall()

    return rows


def insert_transcription(user_id, file_path, metadata):
    if user_id is not None:
        try:
            cursor = connection.execute(
                """
                INSERT INTO transcriptions (user_id, file_name, file_path, created_at)
                VALUES (%s, %s, %s, CURRENT_TIMESTAMP)
                RETURNING file_id;
                """,
                [user_id, metadata["filename"], file_path],
            )

            row = cursor.fetchone()

            insert_metadata(row[0], metadata)

            connection.commit()

            return row[0]

        except Exception:
            connection.rollback()
            raise


def insert_metadata(file_id, metadata):
    cursor = connection.execute(
        """
        INSERT INTO audio_metadata
        (file_id, duration, file_size, audio_format, bitrate, sample_rate, channels)
        VALUES (%s, %s, %s, %s, %s, %s, %s);
        """,
        [
            file_id,
            metadata["seconds"],
            metadata["size_bytes"],
            metadata["audio_format"],
            metadata["bitrate_bps"],
            metadata["sample_rate_hz"],
            metadata["channels"],
        ],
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
