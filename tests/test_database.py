import sqlite3

import pytest

from database.connection import getConnection


def test_foreign_key_constraint(test_database):
    connection = getConnection()

    try:
        with pytest.raises(sqlite3.IntegrityError):
            connection.execute(
                """
                INSERT INTO transactions (
                    type, amount, category_id, date
                )
                VALUES (?, ?, ?, ?)
                """,
                ("expense", 1000, 999, "2026-12-22"),
            )

    finally:
        connection.close()


def test_negative_amount_constraint(test_database):
    connection = getConnection()

    try:
        with pytest.raises(sqlite3.IntegrityError):
            connection.execute(
                """
                    INSERT INTO transactions (
                        type, amount, category_id, date
                    )
                    VALUES (?, ?, ?, ?)
                    """,
                ("expense", -100, 999, "2026-12-22"),
            )

    finally:
        connection.close()


def test_duplicate_category_constraint(test_database):
    connection = getConnection()

    try:
        connection.execute(
            """
            INSERT INTO categories (name, type)
            VALUES (?, ?)
            """,
            ("Food", "expense"),
        )

        connection.commit()

        with pytest.raises(sqlite3.IntegrityError):
            connection.execute(
                """
                INSERT INTO categories (name, type)
                VALUES (?, ?)
                """,
                ("Food", "expense"),
            )

    finally:
        connection.close()


def test_delete_restrict(test_database):
    connection = getConnection()

    try:
        cursor = connection.execute(
            """
            INSERT INTO categories (name, type)
            VALUES (?, ?)
            """,
            ("Food", "expense"),
        )

        category_id = cursor.lastrowid

        connection.execute(
            """
            INSERT INTO transactions (
                type, amount, category_id, date
            )
            VALUES (?, ?, ?, ?)
            """,
            ("expense", 15000, category_id, "2026-12-22"),
        )

        connection.commit()

        with pytest.raises(sqlite3.IntegrityError):
            connection.execute("DELETE FROM categories WHERE id = ?", (category_id,))

    finally:
        connection.close()


def test_database_persistence(test_database):
    connection = getConnection()

    try:
        connection.execute(
            """
            INSERT INTO categories (name, type)
            VALUES (?, ?)
            """,
            ("Salary", "income"),
        )

        connection.commit()

    finally:
        connection.close()

    new_connection = getConnection()

    try:
        row = new_connection.execute(
            """
            SELECT name, type
            FROM categories
            WHERE name = ?
            """,
            ("Salary",),
        ).fetchone()

        assert row == ("Salary", "income")

    finally:
        new_connection.close()
