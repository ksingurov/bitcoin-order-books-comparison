from decimal import Decimal, ROUND_HALF_UP
from collections.abc import Iterable, Sequence
from typing import TypeAlias
import json


PriceSizePair: TypeAlias = Sequence[str]
"""Single ask level represented as (price, size) strings."""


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


if __name__ == "__main__":
    with open("ask-side-coinbase-BTC-USD.json", 'r') as f:
        ask_side_items = json.load(f)
    bid_size = Decimal("0.2")  # Set bid size
    result = get_quote(ask_side_items, bid_size)
    print(result)
