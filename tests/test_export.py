import csv

import pytest

import services.export_service as export_module
from services.category_service import CategoryService
from services.transaction_service import TransactionService


@pytest.fixture
def export_setup(test_database, tmp_path, monkeypatch):
    export_dir = tmp_path / "exports"

    monkeypatch.setattr(export_module, "EXPORT_DIR", export_dir)

    category_service = CategoryService()
    transaction_service = TransactionService()

    category_service.createCategory("Food", "expense")

    food_id = category_service.repository.getCategories()[0].id

    transaction_service.createTransaction(
        "expense", 15000, food_id, "2026-12-22", "Lunch"
    )

    transaction_service.createTransaction(
        "expense", 25000, food_id, "2026-11-22", "Dinner"
    )

    return export_module.ExportService(), export_dir


def test_export_all(export_setup):
    service, export_dir = export_setup

    result = service.exportAll("transactions.csv")

    file_path = export_dir / "transactions.csv"

    assert file_path.exists()
    assert "2 transactions" in result

    with file_path.open("r", encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))

    assert len(rows) == 2


def test_export_monthly(export_setup):
    service, export_dir = export_setup

    service.exportMonthly("2026-12", "december.csv")

    file_path = export_dir / "december.csv"

    with file_path.open("r", encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))

    assert len(rows) == 1
    assert rows[0]["description"] == "Lunch"


def test_export_existing_file(export_setup):
    service, _ = export_setup

    service.exportAll("transactions.csv")

    with pytest.raises(FileExistsError):
        service.exportAll("transactions.csv")


def test_export_invalid_extension(export_setup):
    service, _ = export_setup

    with pytest.raises(ValueError):
        service.exportAll("transactions.txt")


def test_export_invalid_month(export_setup):
    service, _ = export_setup

    with pytest.raises(ValueError):
        service.exportMonthly("2026-13", "invalid.csv")
