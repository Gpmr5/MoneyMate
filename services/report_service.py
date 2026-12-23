from datetime import datetime

from repositories.report_repository import ReportRepository


class ReportService:
    def __init__(self):
        self.repository = ReportRepository()

    def totalIncome(self):
        total = self.repository.getTotalIncome()

        return f"Total Income: {total:,} MNT"

    def totalExpenses(self):
        total = self.repository.getTotalExpenses()

        return f"Total Expenses: {total:,} MNT"

    def calculateBalance(self):
        income = self.repository.getTotalIncome()
        expenses = self.repository.getTotalExpenses()

        balance = income - expenses

        return (
            "\nFinancial Summary:\n"
            f"Total Income: {income:,} MNT\n"
            f"Total Expenses: {expenses:,} MNT\n"
            "------------------------------\n"
            f"Balance: {balance:,} MNT"
        )

    def monthlyReport(self, month):
        if not isinstance(month, str):
            raise TypeError("Month must be text.")

        try:
            parsed = datetime.strptime(month, "%Y-%m")
        except ValueError:
            raise ValueError("Invalid month. Use YYYY-MM.")

        if parsed.strftime("%Y-%m") != month:
            raise ValueError("Invalid month. Use YYYY-MM.")

        report = self.repository.getMonthlyReport(month)

        income = report["income"]
        expenses = report["expenses"]
        balance = income - expenses

        return (
            f"\nMonthly Financial Report: {month}\n"
            "--------------------------------\n"
            f"Total Income: {income:,} MNT\n"
            f"Total Expenses: {expenses:,} MNT\n"
            f"Balance: {balance:,} MNT"
        )

    def categoryExpenseReport(self, month):
        if not isinstance(month, str):
            raise TypeError("Month must be text.")

        try:
            parsed = datetime.strptime(month, "%Y-%m")
        except ValueError as error:
            raise ValueError("Invalid month. Use YYYY-MM.") from error

        if parsed.strftime("%Y-%m") != month:
            raise ValueError("Invalid month. Use YYYY-MM.")

        categories = self.repository.getCategoryExpenseReport(month)

        if not categories:
            return (
                f"Expense Report by Category: {month}\n"
                "No expenses found for this month."
            )

        result = f"Expense Report by Category: {month}\n" + "-" * 40 + "\n"

        total_expenses = 0

        for category in categories:
            name = category["category"]
            amount = category["total"]

            total_expenses += amount

            result += f"{name:<18} {amount:>12,} MNT\n"

        result += "-" * 40 + f"\nTotal Expenses: {total_expenses:,} MNT"

        return result
