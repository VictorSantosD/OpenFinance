import datetime
from dataclasses import dataclass, field, replace
from decimal import Decimal
from uuid import UUID, uuid4

from openfinance.domain.entities.category import Category
from openfinance.domain.enums.classification_source import ClassificationSource
from openfinance.domain.enums.transaction_type import TransactionType


@dataclass(frozen=True, eq=False)
class Transaction:
    date: datetime.date
    description: str
    amount: Decimal
    type: TransactionType
    id: UUID = field(default_factory=uuid4)
    category_id: UUID | None = None
    classification_source: ClassificationSource = ClassificationSource.NAO_CLASSIFICADA

    def __post_init__(self) -> None:
        if not self.amount.is_finite():
            raise ValueError("O valor da transação deve ser finito.")

        if self.amount <= Decimal("0"):
            raise ValueError("O valor da transação deve ser maior que zero.")

        description = self.description.strip()

        if not description:
            raise ValueError("A descrição da transação não pode estar vazia.")

        exponent = self.amount.as_tuple().exponent

        if isinstance(exponent, int) and exponent < -2:
            raise ValueError("O valor deve possuir no máximo duas casas decimais.")

        object.__setattr__(self, "description", description)

    def classify(
        self,
        category: Category,
        source: ClassificationSource,
    ) -> "Transaction":
        if self.type != category.type:
            raise ValueError(
                "O tipo da categoria deve ser compatível com o tipo da transação."
            )

        return replace(
            self,
            category_id=category.id,
            classification_source=source,
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Transaction):
            return NotImplemented

        return type(self) is type(other) and self.id == other.id

    def __hash__(self) -> int:
        return hash((type(self), self.id))
