from dataclasses import dataclass, field
from uuid import UUID, uuid4

from openfinance.domain.enums.transaction_type import TransactionType


@dataclass(frozen=True, eq=False)
class Category:
    name: str
    type: TransactionType
    id: UUID = field(default_factory=uuid4)

    def __post_init__(self) -> None:
        name = self.name.strip()

        if not name:
            raise ValueError("O nome da categoria não pode estar vazio.")

        object.__setattr__(self, "name", name)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Category):
            return NotImplemented

        return type(self) is type(other) and self.id == other.id

    def __hash__(self) -> int:
        return hash((type(self), self.id))
