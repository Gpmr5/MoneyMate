import pytest

from services.category_service import CategoryService
from services.transaction_service import TransactionService


@pytest.fixture
def expense_category(test_database):
    category_service = CategoryService()

    category_service.createCategory("Food", "expense")

    categories = category_service.repository.getCategories()

    return categories[0].id


def test_create_transaction(expense_category):
    service = TransactionService()

    result = service.createTransaction(
        "expense", 15000, expense_category, "2026-12-22", "Lunch"
    )

    assert "created successfully" in result


def test_negative_amount(expense_category):
    service = TransactionService()

    with pytest.raises(ValueError):
        service.createTransaction("expense", -100, expense_category, "2026-12-22")


def test_invalid_date(expense_category):
    service = TransactionService()

    with pytest.raises(ValueError):
        service.createTransaction("expense", 15000, expense_category, "2026-02-30")


def test_category_type_mismatch(expense_category):
    service = TransactionService()

    with pytest.raises(ValueError):
        service.createTransaction("income", 15000, expense_category, "2026-12-22")
