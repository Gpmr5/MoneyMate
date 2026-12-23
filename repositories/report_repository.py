from database.connection import getConnection


class ReportRepository:
    def getTotalIncome(self):
        connection = getConnection()

        try:
            cursor = connection.execute(
                """
                SELECT COALESCE(SUM(amount), 0)
                FROM transactions
                WHERE type = ?
                """,
                ("income",),
            )

            return cursor.fetchone()[0]

        finally:
            connection.close()

    def getTotalExpenses(self):
        connection = getConnection()

        try:
            cursor = connection.execute(
                """
                SELECT COALESCE(SUM(amount), 0)
                FROM transactions
                WHERE type = ?
                """,
                ("expense",),
            )

            return cursor.fetchone()[0]

        finally:
            connection.close()

    def getMonthlyReport(self, month):
        connection = getConnection()

        try:
            cursor = connection.execute(
                """
                SELECT
                    COALESCE(
                        SUM(
                            CASE
                                WHEN type = 'income' THEN amount
                                ELSE 0
                            END
                        ),
                        0
                    ) AS total_income,

                    COALESCE(
                        SUM(
                            CASE
                                WHEN type = 'expense' THEN amount
                                ELSE 0
                            END
                        ),
                        0
                    ) AS total_expenses

                FROM transactions
                WHERE substr(date, 1, 7) = ?
                """,
                (month,),
            )

            row = cursor.fetchone()

            return {"income": row[0], "expenses": row[1]}

        finally:
            connection.close()

    def getCategoryExpenseReport(self, month):
        connection = getConnection()

        try:
            cursor = connection.execute(
                """
                SELECT
                    c.id,
                    c.name,
                    SUM(t.amount) AS total_expense
                FROM transactions AS t
                JOIN categories AS c
                    ON t.category_id = c.id
                WHERE t.type = 'expense'
                    AND substr(t.date, 1, 7) = ?
                GROUP BY c.id, c.name
                ORDER BY total_expense DESC, c.name ASC
                """,
                (month,),
            )

            rows = cursor.fetchall()

            return [
                {"category_id": row[0], "category": row[1], "total": row[2]}
                for row in rows
            ]

        finally:
            connection.close()
