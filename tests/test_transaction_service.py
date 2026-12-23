import pytest

from services.category_service import CategoryService
from services.transaction_service import TransactionService


@pytest.fixture
def sample_service(test_database):
    category_service = CategoryService()
    transaction_service = TransactionService()

    category_service.createCategory("Salary", "income")
    category_service.createCategory("Food", "expense")

    categories = category_service.repository.getCategories()

    salary_id = next(c.id for c in categories if c.name == "Salary")

    food_id = next(c.id for c in categories if c.name == "Food")

    transaction_service.createTransaction(
        "income", 2500000, salary_id, "2026-12-22", "Monthly salary"
    )

    transaction_service.createTransaction(
        "expense", 15000, food_id, "2026-12-22", "Lunch"
    )

    transactions = transaction_service.transaction_repository.getTransactions()

    income_id = next(t.id for t in transactions if t.type == "income")

    expense_id = next(t.id for t in transactions if t.type == "expense")

    return {
        "service": transaction_service,
        "salary_id": salary_id,
        "food_id": food_id,
        "income_id": income_id,
        "expense_id": expense_id,
    }


def test_list_transactions(sample_service):
    service = sample_service["service"]

    result = service.listTransactions()

    assert "Monthly salary" in result
    assert "Lunch" in result


def test_show_transaction(sample_service):
    service = sample_service["service"]
    transaction_id = sample_service["expense_id"]

    result = service.showTransaction(transaction_id)

    assert "15,000" in result
    assert "Lunch" in result


def test_show_missing_transaction(sample_service):
    service = sample_service["service"]

    with pytest.raises(ValueError, match="not found"):
        service.showTransaction(999999)


def test_update_transaction(sample_service):
    service = sample_service["service"]

    result = service.updateTransaction(
        sample_service["expense_id"],
        "expense",
        20000,
        sample_service["food_id"],
        "2026-12-23",
        "Dinner",
    )

    assert "updated successfully" in result

    updated = service.transaction_repository.getTransactionById(
        sample_service["expense_id"]
    )

    assert updated.amount == 20000
    assert updated.description == "Dinner"


def test_delete_transaction(sample_service):
    service = sample_service["service"]
    transaction_id = sample_service["expense_id"]

    result = service.deleteTransaction(transaction_id)

    assert "deleted successfully" in result

    assert service.transaction_repository.getTransactionById(transaction_id) is None


def test_delete_missing_transaction(sample_service):
    service = sample_service["service"]

    with pytest.raises(ValueError, match="not found"):
        service.deleteTransaction(999999)


def test_invalid_transaction_type(sample_service):
    service = sample_service["service"]

    with pytest.raises(ValueError, match="Transaction type must be"):
        service.validateType("other")


def test_invalid_amount(sample_service):
    service = sample_service["service"]

    with pytest.raises(ValueError):
        service.validateAmount(-100)


def test_zero_amount(sample_service):
    service = sample_service["service"]

    with pytest.raises(ValueError):
        service.validateAmount(0)


def test_invalid_amount_string(sample_service):
    service = sample_service["service"]

    with pytest.raises(ValueError):
        service.validateAmount("abc")


def test_invalid_category_id(sample_service):
    service = sample_service["service"]

    with pytest.raises(ValueError):
        service.validateCategory(999999, "expense")


def test_category_type_mismatch(sample_service):
    service = sample_service["service"]

    with pytest.raises(ValueError):
        service.validateCategory(sample_service["food_id"], "income")


def test_invalid_date(sample_service):
    service = sample_service["service"]

    with pytest.raises(ValueError):
        service.validateDate("2026-02-30")


def test_invalid_date_format(sample_service):
    service = sample_service["service"]

    with pytest.raises(ValueError):
        service.validateDate("2026-1-5")


def test_transactions_by_date(sample_service):
    service = sample_service["service"]

    result = service.transactionsByDate("2026-12-22")

    assert "Monthly salary" in result
    assert "Lunch" in result


def test_transactions_by_month(sample_service):
    service = sample_service["service"]

    result = service.transactionsByMonth("2026-12")

    assert "Monthly salary" in result
    assert "Lunch" in result


def test_transactions_between(sample_service):
    service = sample_service["service"]

    result = service.transactionsBetween("2026-12-01", "2026-12-31")

    assert "Monthly salary" in result
    assert "Lunch" in result


def test_transactions_by_type(sample_service):
    service = sample_service["service"]

    result = service.transactionsByType("income")

    assert "Monthly salary" in result
    assert "Lunch" not in result


def test_transactions_by_category(sample_service):
    service = sample_service["service"]

    result = service.transactionsByCategory("Food")

    assert "Lunch" in result
    assert "Monthly salary" not in result


def test_search_transactions(sample_service):
    service = sample_service["service"]

    result = service.searchTransactions("salary")

    assert "Monthly salary" in result
    assert "Lunch" not in result


def test_invalid_month(sample_service):
    service = sample_service["service"]

    with pytest.raises(ValueError):
        service.transactionsByMonth("2026-13")


def test_invalid_date_range(sample_service):
    service = sample_service["service"]

    with pytest.raises(ValueError):
        service.transactionsBetween("2026-12-31", "2026-12-01")


def test_empty_search_keyword(sample_service):
    service = sample_service["service"]

    with pytest.raises(ValueError):
        service.searchTransactions("")


def test_no_matching_transactions(sample_service):
    service = sample_service["service"]

    result = service.searchTransactions("Django")

    assert "No matching transactions" in result


def test_invalid_type_object(sample_service):
    service = sample_service["service"]

    with pytest.raises(TypeError):
        service.validateType(123)


def test_invalid_date_object(sample_service):
    service = sample_service["service"]

    with pytest.raises(TypeError):
        service.validateDate(123)


def test_invalid_description(sample_service):
    service = sample_service["service"]

    with pytest.raises(TypeError):
        service.createTransaction(
            "expense", 1000, sample_service["food_id"], "2026-12-22", 123
        )
