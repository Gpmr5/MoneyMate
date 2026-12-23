import pytest

import database.connection as db_module


@pytest.fixture
def test_database(tmp_path, monkeypatch):
    test_db = tmp_path / "test_moneymate.db"

    monkeypatch.setattr(db_module, "DATABASE_FILE", test_db)

    db_module.initializeDatabase()

    return test_db
