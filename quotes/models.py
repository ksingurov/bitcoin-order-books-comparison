from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from typing import Sequence, TypeAlias

PriceSizePair: TypeAlias = Sequence[str]


@dataclass(frozen=True)
class Quote:
    """Snapshot representing the quote for a single exchange."""

    exchange: str
    amount: Decimal
    timestamp: datetime
