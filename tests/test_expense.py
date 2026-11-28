import pytest

from expense import Expense
from validator import (
    validate_amount,
    validate_date,
    validate_category,
    validate_description
)


def test_valid_amount():
    assert validate_amount("500") == 500.0


def test_invalid_amount():
    with pytest.raises(ValueError):
        validate_amount("-100")


def test_zero_amount():
    with pytest.raises(ValueError):
        validate_amount("0")


def test_non_numeric_amount():
    with pytest.raises(ValueError):
        validate_amount("abc")


def test_valid_date():
    assert validate_date("2026-11-28") == "2026-11-28"


def test_invalid_date():
    with pytest.raises(ValueError):
        validate_date("28-11-2026")


def test_valid_category():
    assert validate_category("Food") == "Food"


def test_empty_category():
    with pytest.raises(ValueError):
        validate_category("   ")


def test_description():
    assert validate_description(" Lunch ") == "Lunch"


def test_expense_creation():
    expense = Expense(
        "2026-11-28",
        "Food",
        250.0,
        "Lunch"
    )

    assert expense.amount == 250.0
    assert expense.category == "Food"


def test_expense_to_dict():
    expense = Expense(
        "2026-11-28",
        "Food",
        250.0,
        "Lunch"
    )

    result = expense.to_dict()

    assert result["category"] == "Food"
    assert result["amount"] == "250.00"