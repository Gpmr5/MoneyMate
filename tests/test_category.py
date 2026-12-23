import pytest

from services.category_service import CategoryService


def test_create_category(test_database):
    service = CategoryService()

    result = service.createCategory("Food", "expense")

    assert "created successfully" in result

    categories = service.repository.getCategories()

    assert len(categories) == 1
    assert categories[0].name == "Food"


def test_empty_category_name(test_database):
    service = CategoryService()

    with pytest.raises(ValueError, match="Category name cannot be empty"):
        service.createCategory("", "expense")


def test_invalid_category_type(test_database):
    service = CategoryService()

    with pytest.raises(ValueError, match="Category type must be"):
        service.createCategory("Food", "other")


def test_duplicate_category(test_database):
    service = CategoryService()

    service.createCategory("Food", "expense")

    with pytest.raises(ValueError):
        service.createCategory("Food", "expense")


def test_show_category(test_database):
    service = CategoryService()

    service.createCategory("Transport", "expense")

    category = service.repository.getCategories()[0]

    result = service.showCategory(category.id)

    assert "Transport" in result


def test_delete_category(test_database):
    service = CategoryService()

    service.createCategory("Shopping", "expense")

    category = service.repository.getCategories()[0]

    service.deleteCategory(category.id)

    assert service.repository.getCategoryById(category.id) is None
