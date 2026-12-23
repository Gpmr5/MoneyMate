import csv
from datetime import datetime
from pathlib import Path

from repositories.transaction_repository import TransactionRepository

PROJECT_ROOT = Path(__file__).resolve().parent.parent
EXPORT_DIR = PROJECT_ROOT / "exports"


class ExportService:
    def __init__(self):
        self.repository = TransactionRepository()

    def writeCSV(self, transactions, filename):
        EXPORT_DIR.mkdir(parents=True, exist_ok=True)

        file_path = (EXPORT_DIR / filename).resolve()

        if not file_path.is_relative_to(EXPORT_DIR.resolve()):
            raise ValueError("Access outside export directory is forbidden.")

        if file_path.suffix.lower() != ".csv":
            raise ValueError("Only .csv files are supported.")

        if file_path.exists():
            raise FileExistsError(f"Export file already exists: {filename}")

        with file_path.open("x", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            writer.writerow(
                ["id", "type", "amount", "category_id", "date", "description"]
            )

            for transaction in transactions:
                writer.writerow(
                    [
                        transaction.id,
                        transaction.type,
                        transaction.amount,
                        transaction.category_id,
                        transaction.date,
                        transaction.description,
                    ]
                )

        return (
            f"Successfully exported {len(transactions)} "
            f"transactions to {file_path.name}"
        )

    def exportAll(self, filename):
        transactions = self.repository.getTransactions()
        return self.writeCSV(transactions, filename)

    def exportMonthly(self, month, filename):
        try:
            parsed = datetime.strptime(month, "%Y-%m")
        except ValueError:
            raise ValueError("Invalid month. Use YYYY-MM.")
        if parsed.strftime("%Y-%m") != month:
            raise ValueError("Invalid month. Use YYYY-MM.")
        transactions = self.repository.getTransactionsByMonth(month)
        return self.writeCSV(transactions, filename)
