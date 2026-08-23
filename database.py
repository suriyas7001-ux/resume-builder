import sqlite3
import json
from datetime import datetime


DATABASE = "resume_builder.db"


def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():

    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS resumes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            data TEXT NOT NULL,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def create_resume(title, data):

    connection = get_connection()

    now = datetime.now().isoformat()

    cursor = connection.execute(
        """
        INSERT INTO resumes
        (title, data, created_at, updated_at)
        VALUES (?, ?, ?, ?)
        """,
        (
            title,
            json.dumps(data),
            now,
            now
        )
    )

    connection.commit()

    resume_id = cursor.lastrowid

    connection.close()

    return resume_id


def get_all_resumes():

    connection = get_connection()

    rows = connection.execute(
        """
        SELECT *
        FROM resumes
        ORDER BY updated_at DESC
        """
    ).fetchall()

    connection.close()

    resumes = []

    for row in rows:

        resumes.append({
            "id": row["id"],
            "title": row["title"],
            "data": json.loads(row["data"]),
            "created_at": row["created_at"],
            "updated_at": row["updated_at"]
        })

    return resumes


def get_resume(resume_id):

    connection = get_connection()

    row = connection.execute(
        """
        SELECT *
        FROM resumes
        WHERE id = ?
        """,
        (resume_id,)
    ).fetchone()

    connection.close()

    if not row:
        return None

    return {
        "id": row["id"],
        "title": row["title"],
        "data": json.loads(row["data"]),
        "created_at": row["created_at"],
        "updated_at": row["updated_at"]
    }


def update_resume(resume_id, title, data):

    connection = get_connection()

    now = datetime.now().isoformat()

    cursor = connection.execute(
        """
        UPDATE resumes

        SET
            title = ?,
            data = ?,
            updated_at = ?

        WHERE id = ?
        """,
        (
            title,
            json.dumps(data),
            now,
            resume_id
        )
    )

    connection.commit()

    updated = cursor.rowcount > 0

    connection.close()

    return updated


def delete_resume(resume_id):

    connection = get_connection()

    cursor = connection.execute(
        """
        DELETE FROM resumes
        WHERE id = ?
        """,
        (resume_id,)
    )

    connection.commit()

    deleted = cursor.rowcount > 0

    connection.close()

    return deleted