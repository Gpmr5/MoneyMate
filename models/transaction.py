class Transaction:
    def __init__(
        self,
        transaction_id,
        transaction_type,
        amount,
        category_id,
        date,
        description="",
    ):
        self.id = transaction_id
        self.type = transaction_type
        self.amount = amount
        self.category_id = category_id
        self.date = date
        self.description = description

    def __str__(self):
        return (
            f"#{self.id} | "
            f"{self.type.upper()} | "
            f"{self.amount:,} MNT | "
            f"Category: {self.category_id} | "
            f"{self.date} | "
            f"{self.description}"
        )
