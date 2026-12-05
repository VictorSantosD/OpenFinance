from dataclasses import FrozenInstanceError
from datetime import date
from decimal import Decimal
from uuid import UUID

import pytest

from openfinance.domain.entities.transaction import Transaction
from openfinance.domain.enums.transaction_type import TransactionType


def test_create_valid_transaction() -> None:
    transaction = Transaction(
        date=date(2026, 12, 5),
        description="UBER TRIP",
        amount=Decimal("25.90"),
        type=TransactionType.DESPESA,
    )

    assert transaction.description == "UBER TRIP"
    assert transaction.amount == Decimal("25.90")
    assert transaction.type == TransactionType.DESPESA


def test_transaction_rejects_zero_amount() -> None:
    with pytest.raises(ValueError):
        Transaction(
            date=date(2026, 12, 5),
            description="UBER TRIP",
            amount=Decimal("0.00"),
            type=TransactionType.DESPESA,
        )


def test_transaction_rejects_negative_amount() -> None:
    with pytest.raises(ValueError):
        Transaction(
            date=date(2026, 12, 5),
            description="UBER TRIP",
            amount=Decimal("-25.90"),
            type=TransactionType.DESPESA,
        )


@pytest.mark.parametrize("description", ["", "   "])
def test_transaction_rejects_empty_description(description: str) -> None:
    with pytest.raises(ValueError):
        Transaction(
            date=date(2026, 12, 5),
            description=description,
            amount=Decimal("25.90"),
            type=TransactionType.DESPESA,
        )


def test_transaction_rejects_invalid_precision() -> None:
    with pytest.raises(ValueError):
        Transaction(
            date=date(2026, 12, 5),
            description="UBER TRIP",
            amount=Decimal("25.999"),
            type=TransactionType.DESPESA,
        )


@pytest.mark.parametrize(
    "amount",
    ["NaN", "sNaN", "Infinity", "-Infinity"],
)
def test_transaction_rejects_non_finite_amounts(amount: str) -> None:
    with pytest.raises(ValueError):
        Transaction(
            date=date(2026, 12, 5),
            description="UBER TRIP",
            amount=Decimal(amount),
            type=TransactionType.DESPESA,
        )


def test_transaction_normalizes_description() -> None:
    transaction = Transaction(
        date=date(2026, 12, 5),
        description="   UBER TRIP   ",
        amount=Decimal("25.90"),
        type=TransactionType.DESPESA,
    )

    assert transaction.description == "UBER TRIP"


def test_transaction_have_unique_ids() -> None:
    transaction1 = Transaction(
        date=date(2026, 12, 5),
        description="UBER TRIP",
        amount=Decimal("25.90"),
        type=TransactionType.DESPESA,
    )

    transaction2 = Transaction(
        date=date(2026, 12, 5),
        description="UBER TRIP",
        amount=Decimal("25.90"),
        type=TransactionType.DESPESA,
    )

    assert isinstance(transaction1.id, UUID)
    assert isinstance(transaction2.id, UUID)
    assert transaction1.id != transaction2.id


def test_transaction_is_immutable() -> None:
    transaction = Transaction(
        date=date(2026, 12, 5),
        description="UBER TRIP",
        amount=Decimal("25.90"),
        type=TransactionType.DESPESA,
    )

    with pytest.raises(FrozenInstanceError):
        transaction.amount = Decimal("30.00")


def test_create_income_transaction() -> None:
    transaction = Transaction(
        date=date(2026, 12, 5),
        description="SALARIO",
        amount=Decimal("5000.00"),
        type=TransactionType.RECEITA,
    )

    assert transaction.amount == Decimal("5000.00")
    assert transaction.type == TransactionType.RECEITA
