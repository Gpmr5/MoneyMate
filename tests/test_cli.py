import pytest

from main import main


@pytest.fixture
def run_cli(test_database, monkeypatch, capsys):
    def _run(commands):
        inputs = iter(commands)

        monkeypatch.setattr("builtins.input", lambda _: next(inputs))

        main()

        return capsys.readouterr().out

    return _run


def test_cli_exit(run_cli):
    output = run_cli(["exit"])

    assert "Goodbye!" in output


def test_cli_help(run_cli):
    output = run_cli(["help", "exit"])

    assert "Category Management" in output or "category add" in output


def test_cli_unknown_command(run_cli):
    output = run_cli(["unknown", "exit"])

    assert "Unknown command" in output


def test_cli_category_add(run_cli):
    output = run_cli(["category add Food expense", "category list", "exit"])

    assert "created successfully" in output
    assert "Food" in output


def test_cli_invalid_arguments(run_cli):
    output = run_cli(["category add Food", "exit"])

    assert "Usage:" in output
