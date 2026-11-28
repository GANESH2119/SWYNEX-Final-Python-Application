from datetime import datetime
import math


def validate_amount(value):
    try:
        amount = float(value)

        if not math.isfinite(amount):
            raise ValueError("Amount must be a valid number.")

        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        return amount

    except (ValueError, TypeError):
        raise ValueError("Please enter a valid positive amount.")


def validate_date(value):
    try:
        datetime.strptime(value, "%Y-%m-%d")
        return value

    except (ValueError, TypeError):
        raise ValueError("Date must be in YYYY-MM-DD format.")


def validate_category(value):
    category = value.strip()

    if not category:
        raise ValueError("Category cannot be empty.")

    return category


def validate_description(value):
    return value.strip()