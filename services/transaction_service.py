import sqlite3
from datetime import date, datetime

from repositories.category_repository import CategoryRepository
from repositories.transaction_repository import TransactionRepository


class TransactionService:
    def __init__(self):
        self.transaction_repository = TransactionRepository()
        self.category_repository = CategoryRepository()

    def validateType(self, transaction_type):
        if not isinstance(transaction_type, str):
            raise TypeError("Transaction type must be text.")

        transaction_type = transaction_type.strip().lower()

        if transaction_type not in ("income", "expense"):
            raise ValueError("Transaction type must be 'income' or 'expense'.")

        return transaction_type

    def validateAmount(self, amount):
        try:
            amount = int(amount)
        except (ValueError, TypeError):
            raise ValueError("Amount must be an integer.")

        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        return amount

    def validateId(self, value):
        try:
            value = int(value)
        except (ValueError, TypeError):
            raise ValueError("ID must be an integer.")

        if value <= 0:
            raise ValueError("ID must be positive.")

        return value

    def validateDate(self, date_string):
        if not isinstance(date_string, str):
            raise TypeError("Date must be text.")

        try:
            parsed = datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Invalid date. Use YYYY-MM-DD.")

        if parsed.strftime("%Y-%m-%d") != date_string:
            raise ValueError("Invalid date. Use YYYY-MM-DD.")

        return date_string

    def validateCategory(self, category_id, transaction_type):
        category_id = self.validateId(category_id)

        category = self.category_repository.getCategoryById(category_id)

        if category is None:
            raise ValueError(f"Category #{category_id} not found.")

        if category.type != transaction_type:
            raise ValueError(
                f"Category '{category.name}' is '{category.type}', "
                f"not '{transaction_type}'."
            )

        return category_id

    def createTransaction(
        self, transaction_type, amount, category_id, date, description=""
    ):
        transaction_type = self.validateType(transaction_type)
        amount = self.validateAmount(amount)
        category_id = self.validateCategory(category_id, transaction_type)
        date = self.validateDate(date)

        if not isinstance(description, str):
            raise TypeError("Description must be text.")

        try:
            transaction_id = self.transaction_repository.createTransaction(
                transaction_type, amount, category_id, date, description
            )

            return f"Transaction #{transaction_id} created successfully!"

        except sqlite3.IntegrityError as error:
            raise ValueError(f"Cannot create transaction: {error}") from error

    def listTransactions(self):
        transactions = self.transaction_repository.getTransactions()

        if not transactions:
            return "No transactions found."

        result = "Transactions:\n"

        for transaction in transactions:
            result += f"{transaction}\n"

        return self.formatTransactions(transactions)

    def showTransaction(self, transaction_id):
        transaction_id = self.validateId(transaction_id)

        transaction = self.transaction_repository.getTransactionById(transaction_id)

        if transaction is None:
            raise ValueError(f"Transaction #{transaction_id} not found.")

        return str(transaction)

    def updateTransaction(
        self,
        transaction_id,
        transaction_type,
        amount,
        category_id,
        date,
        description="",
    ):
        transaction_id = self.validateId(transaction_id)

        existing = self.transaction_repository.getTransactionById(transaction_id)

        if existing is None:
            raise ValueError(f"Transaction #{transaction_id} not found.")

        transaction_type = self.validateType(transaction_type)
        amount = self.validateAmount(amount)

        category_id = self.validateCategory(category_id, transaction_type)

        date = self.validateDate(date)

        if not isinstance(description, str):
            raise TypeError("Description must be text.")

        try:
            updated = self.transaction_repository.updateTransaction(
                transaction_id, transaction_type, amount, category_id, date, description
            )

            if not updated:
                raise ValueError(f"Transaction #{transaction_id} not found.")

            return f"Transaction #{transaction_id} updated successfully!"

        except sqlite3.IntegrityError as error:
            raise ValueError(f"Cannot update transaction: {error}") from error

    def deleteTransaction(self, transaction_id):
        transaction_id = self.validateId(transaction_id)

        existing = self.transaction_repository.getTransactionById(transaction_id)

        if existing is None:
            raise ValueError(f"Transaction #{transaction_id} not found.")

        deleted = self.transaction_repository.deleteTransaction(transaction_id)

        if not deleted:
            raise ValueError(f"Transaction #{transaction_id} not found.")

        return f"Transaction #{transaction_id} deleted successfully!"

    def transactionsToday(self):
        today = date.today().isoformat()

        transactions = self.transaction_repository.getTransactionsByDate(today)

        return self.formatTransactions(transactions)

    def transactionsByDate(self, date_string):
        date_string = self.validateDate(date_string)

        transactions = self.transaction_repository.getTransactionsByDate(date_string)

        return self.formatTransactions(transactions)

    def transactionsByMonth(self, month):
        try:
            parsed = datetime.strptime(month, "%Y-%m")
        except ValueError:
            raise ValueError("Invalid month. Use YYYY-MM.")

        if parsed.strftime("%Y-%m") != month:
            raise ValueError("Invalid month. Use YYYY-MM.")

        transactions = self.transaction_repository.getTransactionsByMonth(month)

        return self.formatTransactions(transactions)

    def transactionsBetween(self, start_date, end_date):
        start_date = self.validateDate(start_date)
        end_date = self.validateDate(end_date)

        if start_date > end_date:
            raise ValueError("Start date cannot be after end date.")

        transactions = self.transaction_repository.getTransactionsBetween(
            start_date, end_date
        )

        return self.formatTransactions(transactions)

    def formatTransactions(self, transactions):
        if not transactions:
            return "No transactions found."
        result = "Transactions:\n"
        for transaction in transactions:
            result += f"{transaction}\n"
        return result

    def transactionsByType(self, transaction_type):
        transaction_type = self.validateType(transaction_type)

        transactions = self.transaction_repository.getTransactionsByType(
            transaction_type
        )

        return self.formatTransactions(transactions)

    def transactionsByCategory(self, category_name):
        if not isinstance(category_name, str):
            raise TypeError("Category name must be text.")

        category_name = category_name.strip()
        if not category_name:
            raise ValueError("Category name cannot be empty.")
        transactions = self.transaction_repository.getTransactionsByCategory(
            category_name
        )
        return self.formatTransactions(transactions)

    def searchTransactions(self, keyword):
        if not isinstance(keyword, str):
            raise TypeError("Search keyword must be text.")
        keyword = keyword.strip()
        if not keyword:
            raise ValueError("Search keyword cannot be empty.")
        transactions = self.transaction_repository.searchTransactions(keyword)
        if not transactions:
            return "No matching transactions found."
        return self.formatTransactions(transactions)
