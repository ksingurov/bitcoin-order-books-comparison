from datetime import datetime, timezone
from decimal import Decimal, ROUND_HALF_UP
from collections.abc import Iterable

from quotes.models import PriceSizePair, Quote


def get_quote(asks: Iterable[PriceSizePair], bid_size: Decimal) -> Decimal:
    """Return the notional amount needed to buy ``bid_size`` units.

    ``Decimal`` is used so cost calculations stay exact, since binary floating-point
    would introduce rounding errors when summing currency values. The function walks
    the ask ladder in order, fills each level up to the remaining demand, and stops 
    once the request is satisfied, returning the total rounded to two decimal places.
    """
    remaining = bid_size
    total = Decimal("0")
    for level in asks:
        if len(level) != 2:
            raise ValueError(f"expected price/size pair, got {level!r}")
        price_str, size_str = level
        if remaining <= 0:
            break
        price = Decimal(price_str)
        size = Decimal(size_str)
        fill = min(size, remaining)
        total += fill * price
        remaining -= fill
    return total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def rank_quotes(
    quotes: Iterable[tuple[str, Decimal | str]],
    *,
    timestamp: datetime | None = None,
) -> list[Quote]:
    """Normalise and order quotes from cheapest to most expensive."""

    snapshot_time = timestamp or datetime.now(timezone.utc)
    ranked = []
    for exchange, amount in quotes:
        normalised = amount if isinstance(amount, Decimal) else Decimal(str(amount))
        ranked.append(Quote(exchange=exchange, amount=normalised, timestamp=snapshot_time))
    return sorted(ranked, key=lambda record: record.amount)


def get_and_rank_quotes(
    exchange_asks: Iterable[tuple[str, Iterable[PriceSizePair]]],
    bid_size: Decimal,
) -> list[Quote]:
    """Compute quotes for each exchange and return them ordered by cost."""

    quotes = []
    for exchange, asks in exchange_asks:
        amount = get_quote(asks, bid_size)
        quotes.append((exchange, amount))
    return rank_quotes(quotes)
