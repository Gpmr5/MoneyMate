from database.connection import getConnection
from models.category import Category


class CategoryRepository:
    def createCategory(self, name, category_type):
        connection = getConnection()

        try:
            cursor = connection.execute(
                """
                INSERT INTO categories (name, type)
                VALUES (?, ?)
                """,
                (name, category_type),
            )

            connection.commit()

            return cursor.lastrowid

        finally:
            connection.close()

    def getCategories(self):
        connection = getConnection()

        try:
            cursor = connection.execute(
                """
                SELECT id, name, type
                FROM categories
                ORDER BY id
                """
            )

            rows = cursor.fetchall()

            return [Category(row[0], row[1], row[2]) for row in rows]

        finally:
            connection.close()

    def getCategoryById(self, category_id):
        connection = getConnection()

        try:
            cursor = connection.execute(
                """
                SELECT id, name, type
                FROM categories
                WHERE id = ?
                """,
                (category_id,),
            )

            row = cursor.fetchone()

            if row is None:
                return None

            return Category(row[0], row[1], row[2])

        finally:
            connection.close()

    def updateCategory(self, category_id, name, category_type):
        connection = getConnection()

        try:
            cursor = connection.execute(
                """
                UPDATE categories
                SET name = ?, type = ?
                WHERE id = ?
                """,
                (name, category_type, category_id),
            )

            connection.commit()

            return cursor.rowcount > 0

        finally:
            connection.close()

    def deleteCategory(self, category_id):
        connection = getConnection()

        try:
            cursor = connection.execute(
                """
                DELETE FROM categories
                WHERE id = ?
                """,
                (category_id,),
            )

            connection.commit()

            return cursor.rowcount > 0

        finally:
            connection.close()
