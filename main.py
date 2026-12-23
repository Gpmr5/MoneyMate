import shlex
import sqlite3

from database.connection import initializeDatabase
from services.category_service import CategoryService
from services.export_service import ExportService
from services.report_service import ReportService
from services.transaction_service import TransactionService


def showHelp():
    return """
MoneyMate CLI Commands

General:
  help
  exit

Category Management:
  category add <name> <income|expense>
  category list
  category show <id>
  category update <id> <name> <income|expense>
  category delete <id>
Transaction Management:
  income add <amount> <category_id> <YYYY-MM-DD> ["description"]
  expense add <amount> <category_id> <YYYY-MM-DD> ["description"]
  transaction list
  transaction show <id>
  transaction update <id> <type> <amount> <category_id> <date> ["description"]
  transaction delete <id>
Financial Reports:
  report income
  report expense
  report monthly <YYYY-MM>
  report categories <YYYY-MM>
  balance
Data Export:
  export csv <filename.csv>
  export monthly <YYYY-MM> <filename.csv>
"""


def categoryCommand(service, operation, *args):

    if operation == "add":
        if len(args) != 2:
            raise ValueError('Usage: category add "name" <income|expense>')

        return service.createCategory(args[0], args[1])

    elif operation == "list":
        if len(args) != 0:
            raise ValueError("Usage: category list")

        return service.listCategories()

    elif operation == "show":
        if len(args) != 1:
            raise ValueError("Usage: category show <id>")

        return service.showCategory(args[0])

    elif operation == "update":
        if len(args) != 3:
            raise ValueError('Usage: category update <id> "name" <income|expense>')

        return service.updateCategory(args[0], args[1], args[2])

    elif operation == "delete":
        if len(args) != 1:
            raise ValueError("Usage: category delete <id>")

        return service.deleteCategory(args[0])

    else:
        raise ValueError(f"Unknown category operation: {operation}")


def transactionCommand(service, operation, *args):

    if operation == "list":
        if args:
            raise ValueError("Usage: transaction list")

        return service.listTransactions()

    elif operation == "show":
        if len(args) != 1:
            raise ValueError("Usage: transaction show <id>")

        return service.showTransaction(args[0])

    elif operation == "update":
        if len(args) not in (5, 6):
            raise ValueError(
                "Usage: transaction update <id> <type> "
                '<amount> <category_id> <YYYY-MM-DD> ["description"]'
            )

        transaction_id = args[0]
        transaction_type = args[1]
        amount = args[2]
        category_id = args[3]
        date = args[4]
        description = args[5] if len(args) == 6 else ""

        return service.updateTransaction(
            transaction_id, transaction_type, amount, category_id, date, description
        )

    elif operation == "delete":
        if len(args) != 1:
            raise ValueError("Usage: transaction delete <id>")

        return service.deleteTransaction(args[0])

    elif operation == "today":
        if args:
            raise ValueError("Usage: transaction today")

        return service.transactionsToday()

    elif operation == "date":
        if len(args) != 1:
            raise ValueError("Usage: transaction date <YYYY-MM-DD>")

        return service.transactionsByDate(args[0])

    elif operation == "month":
        if len(args) != 1:
            raise ValueError("Usage: transaction month <YYYY-MM>")

        return service.transactionsByMonth(args[0])

    elif operation == "between":
        if len(args) != 2:
            raise ValueError("Usage: transaction between <start_date> <end_date>")

        return service.transactionsBetween(args[0], args[1])
    elif operation == "type":
        if len(args) != 1:
            raise ValueError("Usage: transaction type <income|expense>")

        return service.transactionsByType(args[0])

    elif operation == "category":
        if len(args) != 1:
            raise ValueError('Usage: transaction category "name"')

        return service.transactionsByCategory(args[0])

    elif operation == "search":
        if len(args) != 1:
            raise ValueError('Usage: transaction search "keyword"')
        return service.searchTransactions(args[0])

    else:
        raise ValueError(f"Unknown transaction operation: {operation}")


def addTransactionCommand(service, transaction_type, *args):

    if len(args) not in (4, 5) or args[0].lower() != "add":
        raise ValueError(
            f"Usage: {transaction_type} add "
            '<amount> <category_id> <YYYY-MM-DD> ["description"]'
        )

    amount = args[1]
    category_id = args[2]
    date = args[3]
    description = args[4] if len(args) == 5 else ""

    return service.createTransaction(
        transaction_type, amount, category_id, date, description
    )


def reportCommand(service, operation, *args):

    if operation == "income":
        if args:
            raise ValueError("Usage: report income")

        return service.totalIncome()

    elif operation == "expense":
        if args:
            raise ValueError("Usage: report expense")

        return service.totalExpenses()

    elif operation == "monthly":
        if len(args) != 1:
            raise ValueError("Usage: report monthly <YYYY-MM>")

        return service.monthlyReport(args[0])

    elif operation == "categories":
        if len(args) != 1:
            raise ValueError("Usage: report categories <YYYY-MM>")

        return service.categoryExpenseReport(args[0])

    else:
        raise ValueError(f"Unknown report operation: {operation}")


def exportCommand(service, operation, *args):

    if operation == "csv":
        if len(args) != 1:
            raise ValueError("Usage: export csv <filename.csv>")

        return service.exportAll(args[0])

    elif operation == "monthly":
        if len(args) != 2:
            raise ValueError("Usage: export monthly <YYYY-MM> <filename.csv>")

        return service.exportMonthly(args[0], args[1])

    else:
        raise ValueError(f"Unknown export operation: {operation}")


def main():
    try:
        initializeDatabase()
        category_service = CategoryService()
        transaction_service = TransactionService()
        report_service = ReportService()
        export_service = ExportService()
    except (sqlite3.Error, OSError) as error:
        print(f"Database initialization failed: {error}")
        return

    print("=" * 40)
    print("       Welcome to MoneyMate!")
    print("    Personal Expense Tracker")
    print("=" * 40)
    print("Type 'help' to see available commands.")

    while True:
        try:
            user_input = input("\nmoneymate> ").strip()
            parts = shlex.split(user_input)

        except ValueError as error:
            print(f"Invalid input: {error}")
            continue

        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not parts:
            continue

        command = parts[0].lower()
        args = parts[1:]

        if command == "exit":
            print("Goodbye!")
            break

        elif command == "help":
            if args:
                print("Usage: help")
            else:
                print(showHelp())

        elif command == "category":
            if not args:
                print("Usage: category <operation> [arguments]")
                continue

            try:
                result = categoryCommand(category_service, args[0].lower(), *args[1:])

                if result is not None:
                    print(result)

            except (ValueError, TypeError, sqlite3.Error) as error:
                print(f"Error: {error}")
        elif command in ("income", "expense"):
            try:
                result = addTransactionCommand(transaction_service, command, *args)

                print(result)

            except (ValueError, TypeError, sqlite3.Error) as error:
                print(f"Error: {error}")

        elif command == "transaction":
            if not args:
                print("Usage: transaction <operation> [arguments]")
                continue

            try:
                result = transactionCommand(
                    transaction_service, args[0].lower(), *args[1:]
                )

                if result is not None:
                    print(result)

            except (ValueError, TypeError, sqlite3.Error) as error:
                print(f"Error: {error}")

        elif command == "report":
            if not args:
                print("Usage: report <income|expense>")
                continue
            try:
                result = reportCommand(report_service, args[0].lower(), *args[1:])
                print(result)
            except (ValueError, TypeError, sqlite3.Error) as error:
                print(f"Error: {error}")

        elif command == "balance":
            if args:
                print("Usage: balance")
                continue

            try:
                result = report_service.calculateBalance()
                print(result)

            except sqlite3.Error as error:
                print(f"Error: {error}")

        elif command == "export":
            if not args:
                print("Usage: export <csv|monthly> [arguments]")
                continue

            try:
                result = exportCommand(export_service, args[0].lower(), *args[1:])

                print(result)
            except (ValueError, OSError) as error:
                print(f"Error: {error}")

        else:
            print(f"Unknown command: {command}")
            print("Type 'help' to see available commands.")


if __name__ == "__main__":
    main()
