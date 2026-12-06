from dataclasses import FrozenInstanceError
from uuid import UUID

import pytest

from openfinance.domain.entities.category import Category
from openfinance.domain.enums.transaction_type import TransactionType


def test_create_expense_category() -> None:
    category = Category(
        name="Alimentação",
        type=TransactionType.DESPESA,
    )

    assert category.name == "Alimentação"
    assert category.type == TransactionType.DESPESA
    assert isinstance(category.id, UUID)


def test_create_income_category() -> None:
    category = Category(
        name="Salário",
        type=TransactionType.RECEITA,
    )

    assert category.name == "Salário"
    assert category.type == TransactionType.RECEITA


@pytest.mark.parametrize("name", ["", "   "])
def test_category_rejects_empty_name(name: str) -> None:
    with pytest.raises(ValueError):
        Category(
            name=name,
            type=TransactionType.DESPESA,
        )


def test_category_normalizes_name() -> None:
    category = Category(
        name="   Transporte   ",
        type=TransactionType.DESPESA,
    )

    assert category.name == "Transporte"


def test_categories_have_unique_ids() -> None:
    first_category = Category(
        name="Transporte",
        type=TransactionType.DESPESA,
    )

    second_category = Category(
        name="Transporte",
        type=TransactionType.DESPESA,
    )

    assert first_category.id != second_category.id


def test_category_is_immutable() -> None:
    category = Category(
        name="Transporte",
        type=TransactionType.DESPESA,
    )

    with pytest.raises(FrozenInstanceError):
        category.name = "Alimentação"


def test_categories_with_same_id_are_equal() -> None:
    first_category = Category(
        name="Alimentação",
        type=TransactionType.DESPESA,
    )

    second_category = Category(
        name="Alimentação e mercado",
        type=TransactionType.DESPESA,
        id=first_category.id,
    )

    assert first_category == second_category


def test_categories_with_different_ids_are_not_equal() -> None:
    first_category = Category(
        name="Alimentação",
        type=TransactionType.DESPESA,
    )

    second_category = Category(
        name="Alimentação",
        type=TransactionType.DESPESA,
    )

    assert first_category != second_category


def test_categories_with_same_id_have_same_hash() -> None:
    first_category = Category(
        name="Alimentação",
        type=TransactionType.DESPESA,
    )

    second_category = Category(
        name="Mercado",
        type=TransactionType.DESPESA,
        id=first_category.id,
    )

    assert hash(first_category) == hash(second_category)


def test_category_is_not_equal_to_another_object_type() -> None:
    category = Category(
        name="Transporte",
        type=TransactionType.DESPESA,
    )

    assert category != object()
    assert category.__eq__(object()) is NotImplemented
