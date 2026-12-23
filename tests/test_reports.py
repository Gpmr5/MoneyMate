import pytest

from services.category_service import CategoryService
from services.report_service import ReportService
from services.transaction_service import TransactionService


@pytest.fixture
def sample_transactions(test_database):
    category_service = CategoryService()
    transaction_service = TransactionService()

    # Create categories
    category_service.createCategory("Salary", "income")
    category_service.createCategory("Food", "expense")

    categories = category_service.repository.getCategories()

    salary_id = next(
        category.id for category in categories if category.name == "Salary"
    )

    food_id = next(category.id for category in categories if category.name == "Food")

    # Add income
    transaction_service.createTransaction(
        "income", 2500000, salary_id, "2026-12-22", "Monthly salary"
    )

    # Add expenses
    transaction_service.createTransaction(
        "expense", 15000, food_id, "2026-12-22", "Lunch"
    )

    transaction_service.createTransaction(
        "expense", 25000, food_id, "2026-12-23", "Dinner"
    )

    return ReportService()


def test_total_income(sample_transactions):
    result = sample_transactions.totalIncome()

    assert "2,500,000" in result


def test_total_expenses(sample_transactions):
    result = sample_transactions.totalExpenses()

    assert "40,000" in result


def test_balance(sample_transactions):
    result = sample_transactions.calculateBalance()

    assert "2,460,000" in result


def test_monthly_report(sample_transactions):
    result = sample_transactions.monthlyReport("2026-12")

    assert "2,500,000" in result
    assert "40,000" in result
    assert "2,460,000" in result


def test_category_report(sample_transactions):
    result = sample_transactions.categoryExpenseReport("2026-12")

    assert "Food" in result
    assert "40,000" in result


def test_invalid_month(sample_transactions):
    with pytest.raises(ValueError):
        sample_transactions.monthlyReport("2026-13")
