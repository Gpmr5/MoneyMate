import sqlite3

from repositories.category_repository import CategoryRepository


class CategoryService:
    def __init__(self):
        self.repository = CategoryRepository()

    def validateName(self, name):
        if not isinstance(name, str):
            raise TypeError("Category name must be text.")

        name = name.strip()

        if not name:
            raise ValueError("Category name cannot be empty.")

        return name

    def validateType(self, category_type):
        if not isinstance(category_type, str):
            raise TypeError("Category type must be text.")

        category_type = category_type.strip().lower()

        if category_type not in ("income", "expense"):
            raise ValueError("Category type must be 'income' or 'expense'.")

        return category_type

    def validateId(self, category_id):
        try:
            category_id = int(category_id)
        except (ValueError, TypeError):
            raise ValueError("Category ID must be an integer.")

        if category_id <= 0:
            raise ValueError("Category ID must be positive.")

        return category_id

    def createCategory(self, name, category_type):
        name = self.validateName(name)
        category_type = self.validateType(category_type)

        try:
            category_id = self.repository.createCategory(name, category_type)

            return f"Category #{category_id} created successfully!"

        except sqlite3.IntegrityError as error:
            if "UNIQUE constraint failed" in str(error):
                raise ValueError(
                    f"Category '{name}' already exists for type '{category_type}'."
                ) from error

            raise ValueError(f"Cannot create category: {error}") from error

    def listCategories(self):
        categories = self.repository.getCategories()

        if not categories:
            return "No categories found."

        result = "Categories:\n"

        for category in categories:
            result += f"{category.id}. {category.name} ({category.type})\n"

        return result

    def showCategory(self, category_id):
        category_id = self.validateId(category_id)

        category = self.repository.getCategoryById(category_id)

        if category is None:
            raise ValueError(f"Category #{category_id} not found.")

        return f"ID: {category.id}\nName: {category.name}\nType: {category.type}"

    def updateCategory(self, category_id, name, category_type):
        category_id = self.validateId(category_id)
        name = self.validateName(name)
        category_type = self.validateType(category_type)

        existing = self.repository.getCategoryById(category_id)

        if existing is None:
            raise ValueError(f"Category #{category_id} not found.")

        try:
            updated = self.repository.updateCategory(category_id, name, category_type)

            if not updated:
                raise ValueError(f"Category #{category_id} not found.")

            return f"Category #{category_id} updated successfully!"

        except sqlite3.IntegrityError as error:
            raise ValueError(f"Cannot update category: {error}") from error

    def deleteCategory(self, category_id):
        category_id = self.validateId(category_id)

        existing = self.repository.getCategoryById(category_id)

        if existing is None:
            raise ValueError(f"Category #{category_id} not found.")

        try:
            deleted = self.repository.deleteCategory(category_id)

            if not deleted:
                raise ValueError(f"Category #{category_id} not found.")

            return f"Category #{category_id} deleted successfully!"

        except sqlite3.IntegrityError as error:
            raise ValueError(
                "Cannot delete category because it is used by transactions."
            ) from error
