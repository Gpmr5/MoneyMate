import pytest

from repositories.category_repository import CategoryRepository
from repositories.transaction_repository import TransactionRepository


@pytest.fixture
def sample_data(test_database):
    category_repo = CategoryRepository()
    transaction_repo = TransactionRepository()

    food_id = category_repo.createCategory("Food", "expense")

    transaction_id = transaction_repo.createTransaction(
        "expense", 15000, food_id, "2026-12-22", "Lunch"
    )

    return transaction_repo, transaction_id


def test_get_transaction_by_id(sample_data):
    repo, transaction_id = sample_data

    transaction = repo.getTransactionById(transaction_id)

    assert transaction is not None
    assert transaction.amount == 15000
    assert transaction.description == "Lunch"


def test_get_transactions(sample_data):
    repo, transaction_id = sample_data

    transactions = repo.getTransactions()

    assert len(transactions) == 1
    assert transactions[0].id == transaction_id
    assert transactions[0].amount == 15000


def test_get_missing_transaction(sample_data):
    repo, _ = sample_data

    transaction = repo.getTransactionById(999999)

    assert transaction is None


def test_update_transaction(sample_data):
    repo, transaction_id = sample_data

    transaction = repo.getTransactionById(transaction_id)

    updated = repo.updateTransaction(
        transaction_id,
        "expense",
        20000,
        transaction.category_id,
        "2026-12-23",
        "Dinner",
    )

    assert updated is True

    updated_transaction = repo.getTransactionById(transaction_id)

    assert updated_transaction.amount == 20000
    assert updated_transaction.description == "Dinner"
    assert updated_transaction.date == "2026-12-23"


def test_delete_transaction(sample_data):
    repo, transaction_id = sample_data

    deleted = repo.deleteTransaction(transaction_id)

    assert deleted is True
    assert repo.getTransactionById(transaction_id) is None


def test_update_missing_transaction(sample_data):
    repo, transaction_id = sample_data

    transaction = repo.getTransactionById(transaction_id)

    updated = repo.updateTransaction(
        999999, "expense", 20000, transaction.category_id, "2026-12-23", "Dinner"
    )

    assert updated is False


def test_delete_missing_transaction(sample_data):
    repo, _ = sample_data

    deleted = repo.deleteTransaction(999999)

    assert deleted is False


def test_filter_by_date(sample_data):
    repo, transaction_id = sample_data

    transactions = repo.getTransactionsByDate("2026-12-22")

    assert len(transactions) == 1
    assert transactions[0].id == transaction_id


def test_filter_by_month(sample_data):
    repo, _ = sample_data

    transactions = repo.getTransactionsByMonth("2026-12")

    assert len(transactions) == 1
    assert transactions[0].date.startswith("2026-12")


def test_filter_between_dates(sample_data):
    repo, _ = sample_data

    transactions = repo.getTransactionsBetween("2026-12-01", "2026-12-31")

    assert len(transactions) == 1


def test_filter_no_matching_date(sample_data):
    repo, _ = sample_data

    transactions = repo.getTransactionsByDate("2025-01-01")

    assert transactions == []


def test_filter_by_type(sample_data):
    repo, _ = sample_data

    transactions = repo.getTransactionsByType("expense")

    assert len(transactions) == 1
    assert transactions[0].type == "expense"


def test_filter_no_matching_type(sample_data):
    repo, _ = sample_data

    transactions = repo.getTransactionsByType("income")

    assert transactions == []


def test_filter_by_category(sample_data):
    repo, transaction_id = sample_data

    transactions = repo.getTransactionsByCategory("Food")

    assert len(transactions) == 1
    assert transactions[0].id == transaction_id


def test_filter_unknown_category(sample_data):
    repo, _ = sample_data

    transactions = repo.getTransactionsByCategory("Unknown")

    assert transactions == []


def test_search_transactions(sample_data):
    repo, transaction_id = sample_data

    transactions = repo.searchTransactions("Lunch")

    assert len(transactions) == 1
    assert transactions[0].id == transaction_id


def test_search_case_insensitive(sample_data):
    repo, _ = sample_data

    transactions = repo.searchTransactions("lunch")

    assert len(transactions) == 1


def test_search_partial_keyword(sample_data):
    repo, _ = sample_data

    transactions = repo.searchTransactions("unc")

    assert len(transactions) == 1


def test_search_no_matches(sample_data):
    repo, _ = sample_data

    transactions = repo.searchTransactions("Django")

    assert transactions == []
