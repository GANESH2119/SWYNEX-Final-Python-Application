from dataclasses import dataclass


@dataclass
class Expense:
    expense_date: str
    category: str
    amount: float
    description: str

    def to_dict(self):
        return {
            "date": self.expense_date,
            "category": self.category,
            "amount": f"{self.amount:.2f}",
            "description": self.description
        }