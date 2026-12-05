import datetime
from dataclasses import dataclass, field
from decimal import Decimal
from uuid import UUID, uuid4

from openfinance.domain.enums.transaction_type import TransactionType


@dataclass(frozen=True)
class Transaction:
    date: datetime.date
    description: str
    amount: Decimal
    type: TransactionType
    id: UUID = field(default_factory=uuid4)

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
