class Category:
    def __init__(self, category_id, name, category_type):
        self.id = category_id
        self.name = name
        self.type = category_type

    def __str__(self):
        return f"{self.id}. {self.name} ({self.type})"
