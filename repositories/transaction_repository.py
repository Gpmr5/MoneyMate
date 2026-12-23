from database.connection import getConnection
from models.transaction import Transaction


class TransactionRepository:
    def createTransaction(
        self, transaction_type, amount, category_id, date, description=""
    ):
        connection = getConnection()

        try:
            cursor = connection.execute(
                """
                INSERT INTO transactions (
                    type,
                    amount,
                    category_id,
                    date,
                    description
                )
                VALUES (?, ?, ?, ?, ?)
                """,
                (transaction_type, amount, category_id, date, description),
            )

            connection.commit()

            return cursor.lastrowid

        finally:
            connection.close()

    def getTransactions(self):
        connection = getConnection()

        try:
            cursor = connection.execute(
                """
                SELECT
                    id,
                    type,
                    amount,
                    category_id,
                    date,
                    description
                FROM transactions
                ORDER BY date DESC, id DESC
                """
            )

            rows = cursor.fetchall()

            return [
                Transaction(row[0], row[1], row[2], row[3], row[4], row[5])
                for row in rows
            ]

        finally:
            connection.close()

    def getTransactionById(self, transaction_id):
        connection = getConnection()

        try:
            cursor = connection.execute(
                """
                SELECT
                    id,
                    type,
                    amount,
                    category_id,
                    date,
                    description
                FROM transactions
                WHERE id = ?
                """,
                (transaction_id,),
            )

            row = cursor.fetchone()

            if row is None:
                return None

            return Transaction(row[0], row[1], row[2], row[3], row[4], row[5])

        finally:
            connection.close()

    def updateTransaction(
        self,
        transaction_id,
        transaction_type,
        amount,
        category_id,
        date,
        description="",
    ):
        connection = getConnection()

        try:
            cursor = connection.execute(
                """
                UPDATE transactions
                SET
                    type = ?,
                    amount = ?,
                    category_id = ?,
                    date = ?,
                    description = ?
                WHERE id = ?
                """,
                (
                    transaction_type,
                    amount,
                    category_id,
                    date,
                    description,
                    transaction_id,
                ),
            )

            connection.commit()

            return cursor.rowcount > 0

        finally:
            connection.close()

    def deleteTransaction(self, transaction_id):
        connection = getConnection()

        try:
            cursor = connection.execute(
                """
                DELETE FROM transactions
                WHERE id = ?
                """,
                (transaction_id,),
            )

            connection.commit()

            return cursor.rowcount > 0

        finally:
            connection.close()

    def getTransactionsByDate(self, date):
        connection = getConnection()

        try:
            cursor = connection.execute(
                """
                SELECT
                    id, type, amount, category_id, date, description
                FROM transactions
                WHERE date = ?
                ORDER BY id DESC
                """,
                (date,),
            )

            rows = cursor.fetchall()

            return [Transaction(*row) for row in rows]

        finally:
            connection.close()

    def getTransactionsByMonth(self, month):
        connection = getConnection()

        try:
            cursor = connection.execute(
                """
                SELECT
                    id, type, amount, category_id, date, description
                FROM transactions
                WHERE substr(date, 1, 7) = ?
                ORDER BY date DESC, id DESC
                """,
                (month,),
            )

            rows = cursor.fetchall()

            return [Transaction(*row) for row in rows]

        finally:
            connection.close()

    def getTransactionsBetween(self, start_date, end_date):
        connection = getConnection()

        try:
            cursor = connection.execute(
                """
                SELECT
                    id, type, amount, category_id, date, description
                FROM transactions
                WHERE date BETWEEN ? AND ?
                ORDER BY date DESC, id DESC
                """,
                (start_date, end_date),
            )

            rows = cursor.fetchall()

            return [Transaction(*row) for row in rows]

        finally:
            connection.close()

    def getTransactionsByType(self, transaction_type):
        connection = getConnection()

        try:
            cursor = connection.execute(
                """
                SELECT
                    id,
                    type,
                    amount,
                    category_id,
                    date,
                    description
                FROM transactions
                WHERE type = ?
                ORDER BY date DESC, id DESC
                """,
                (transaction_type,),
            )

            rows = cursor.fetchall()

            return [Transaction(*row) for row in rows]

        finally:
            connection.close()

    def getTransactionsByCategory(self, category_name):
        connection = getConnection()

        try:
            cursor = connection.execute(
                """
                SELECT
                    t.id,
                    t.type,
                    t.amount,
                    t.category_id,
                    t.date,
                    t.description
                FROM transactions AS t
                JOIN categories AS c
                    ON t.category_id = c.id
                WHERE c.name = ?
                ORDER BY t.date DESC, t.id DESC
                """,
                (category_name,),
            )

            rows = cursor.fetchall()

            return [Transaction(*row) for row in rows]

        finally:
            connection.close()

    def searchTransactions(self, keyword):
        connection = getConnection()

        try:
            cursor = connection.execute(
                """
                SELECT
                    id,
                    type,
                    amount,
                    category_id,
                    date,
                    description
                FROM transactions
                WHERE description LIKE ?
                ORDER BY date DESC, id DESC
                """,
                (f"%{keyword}%",),
            )

            rows = cursor.fetchall()

            return [Transaction(*row) for row in rows]

        finally:
            connection.close()
